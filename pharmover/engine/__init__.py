# -*- coding: utf-8 -*-
"""
Layer 3: 计算引擎层 — rNPV / 可比交易 / 敏感性分析

原则：所有计算逻辑是纯 Python 函数，输入确定 → 输出确定。
不使用随机种子之外的任何不可复现依赖。
"""

import numpy as np
import pandas as pd
from dataclasses import dataclass, field
from typing import Optional

from pharmover import config
from pharmover.knowledge.benchmarks import get_pos, get_royalty_range, comp_multiples
from pharmover.knowledge.schema import load_trade_deals


# ──────────────────────────────────────────────────────
# rNPV 估值
# ──────────────────────────────────────────────────────

@dataclass
class Asset:
    """一个管线资产"""
    name: str
    therapeutic_area: str       # Oncology / Neuroscience / ...
    phase: str                  # Phase I / Phase II / Phase III / Approved
    peak_sales: float           # 峰值销售额 ($M)
    launch_year: int            # 预计上市年份
    patent_expiry_year: int     # 专利到期年份

    # 可选覆盖
    pos_override: Optional[float] = None
    cogs_pct: float = config.COGS_PCT
    sgna_pct: float = config.SGNA_PCT

    @property
    def pos(self) -> float:
        if self.pos_override is not None:
            return self.pos_override
        return get_pos(self.therapeutic_area, self.phase)

    @property
    def commercial_years(self) -> int:
        return self.patent_expiry_year - self.launch_year


@dataclass
class rNPVResult:
    """rNPV 计算结果"""
    asset_name: str
    peak_sales: float
    pos: float
    npv_unadjusted: float      # 未调整 NPV ($M)
    rnpv: float                 # 风险调整后 NPV ($M)
    cash_flows: list[float] = field(repr=False)

    def summary(self) -> str:
        return (f"{self.asset_name}: Peak Sales ${self.peak_sales:.0f}M | "
                f"PoS {self.pos:.0%} | unadj-NPV ${self.npv_unadjusted:.0f}M | "
                f"rNPV ${self.rnpv:.0f}M")


def build_sales_ramp(peak_sales: float, n_years: int) -> list[float]:
    """
    销售爬坡曲线：前 3 年从 30% → 65% → 85%，第 4 年及以后为 100%
    """
    ramp = [0.30, 0.65, 0.85]
    sales = []
    for yr in range(n_years):
        if yr < len(ramp):
            sales.append(peak_sales * ramp[yr])
        else:
            sales.append(peak_sales)
    return sales


def calculate_rnpv(asset: Asset, discount_rate: float = config.DISCOUNT_RATE,
                   tax_rate: float = config.TAX_RATE) -> rNPVResult:
    """
    计算单个管线资产的 rNPV。
    
    流程:
      Sales × (1 - COGS% - SG&A%) = FCF
      FCF 逐年 DCF 折现 → NPV
      NPV × PoS → rNPV
    """
    n = asset.commercial_years
    if n <= 0:
        n = 8  # fallback

    sales = build_sales_ramp(asset.peak_sales, n)
    opex_pct = asset.cogs_pct + asset.sgna_pct
    fcf = [s * (1 - opex_pct) for s in sales]
    
    # DCF 折现
    npv = 0.0
    cash_flows = []
    for t, c in enumerate(fcf, start=1):
        pv = c / ((1 + discount_rate) ** t)
        cash_flows.append(pv)
        npv += pv

    return rNPVResult(
        asset_name=asset.name,
        peak_sales=asset.peak_sales,
        pos=asset.pos,
        npv_unadjusted=npv,
        rnpv=npv * asset.pos,
        cash_flows=cash_flows,
    )


def portfolio_rnpv(assets: list[Asset]) -> pd.DataFrame:
    """组合 rNPV：对每个资产单独计算并汇总"""
    results = []
    for a in assets:
        r = calculate_rnpv(a)
        results.append({
            "资产": r.asset_name,
            "适应症": a.therapeutic_area,
            "阶段": a.phase,
            "PoS": f"{r.pos:.0%}",
            "峰值销售($M)": f"{r.peak_sales:.0f}",
            "未调整NPV($M)": f"{r.npv_unadjusted:.0f}",
            "rNPV($M)": f"{r.rnpv:.0f}",
        })
    df = pd.DataFrame(results)
    df.loc["合计"] = ["合计", "", "", "", "", "", f"{sum(r.rnpv for r in [calculate_rnpv(a) for a in assets]):.0f}"]
    return df


# ──────────────────────────────────────────────────────
# 可比交易分析
# ──────────────────────────────────────────────────────

def find_comparable_deals(df: pd.DataFrame, modality: str = None,
                          phase: str = None, therapeutic_area: str = None,
                          years_back: int = 5) -> pd.DataFrame:
    """
    从交易库中找出可比交易。
    
    Args:
        df: 全量交易数据
        modality: 模态过滤 (ADC / mAb / ...)
        phase: 阶段过滤 (Phase II / Phase III / ...)
        therapeutic_area: 治疗领域过滤
        years_back: 过去几年内的交易
    Returns:
        符合条件且按总包降序排列的交易
    """
    mask = pd.Series(True, index=df.index)
    if modality:
        mask &= (df["modality"] == modality)
    if phase:
        mask &= (df["phase_at_deal"] == phase)
    if therapeutic_area:
        mask &= (df["therapeutic_area"] == therapeutic_area)
    
    result = df[mask].copy()
    if not result.empty:
        result = result.sort_values("total_deal_value", ascending=False)
    return result


def comparable_summary(deals: pd.DataFrame) -> dict:
    """对可比交易做统计摘要"""
    empty_result = {"count": 0, "upfront_median": 0, "upfront_q1": 0, "upfront_q3": 0,
                    "total_median": 0, "total_q1": 0, "total_q3": 0,
                    "royalty_low_median": 0, "royalty_high_median": 0, "top_deals": []}
    
    if deals.empty:
        return {**empty_result, "message": "无可比交易"}
    
    return {
        "count": len(deals),
        "upfront_median": np.median(deals["upfront_payment"]),
        "upfront_q1": np.percentile(deals["upfront_payment"], 25),
        "upfront_q3": np.percentile(deals["upfront_payment"], 75),
        "total_median": np.median(deals["total_deal_value"]),
        "total_q1": np.percentile(deals["total_deal_value"], 25),
        "total_q3": np.percentile(deals["total_deal_value"], 75),
        "royalty_low_median": np.median(deals["royalty_rate_low"].dropna()) if "royalty_rate_low" in deals.columns else 0,
        "royalty_high_median": np.median(deals["royalty_rate_high"].dropna()) if "royalty_rate_high" in deals.columns else 0,
        "top_deals": deals.head(5)[["licensor", "licensee", "asset_name", "upfront_payment", "total_deal_value"]].to_dict("records"),
    }


# ──────────────────────────────────────────────────────
# 敏感性分析
# ──────────────────────────────────────────────────────

def sensitivity_analysis(asset: Asset, param: str = "peak_sales",
                         variations: list[float] = None) -> pd.DataFrame:
    """
    单参数敏感性分析。
    
    Args:
        asset: 管线资产
        param: 变动的参数 (peak_sales / pos / discount_rate)
        variations: 变化范围，默认 [-30%, -20%, -10%, 0, +10%, +20%, +30%]
    """
    if variations is None:
        variations = [-0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3]
    
    rows = []
    base = Asset(**{k: v for k, v in asset.__dict__.items() if not k.startswith("_")})
    
    # 先算基准 rNPV（var = 0）
    base_rnpv = calculate_rnpv(base).rnpv
    
    for var in variations:
        if param == "peak_sales":
            base.peak_sales = asset.peak_sales * (1 + var)
            label = f"Peak Sales {asset.peak_sales*(1+var):.0f}M"
        elif param == "pos":
            base.pos_override = min(asset.pos * (1 + var), 1.0)
            label = f"PoS {base.pos_override:.0%}"
        elif param == "discount_rate":
            r_value = config.DISCOUNT_RATE + var
            result = calculate_rnpv(base, discount_rate=r_value)
            rows.append({"假设": f"r={r_value:.1%}", "rNPV($M)": f"{result.rnpv:.0f}",
                         "变化": f"{result.rnpv/base_rnpv-1:+.1%}" if var != 0 else "--"})
            continue
        else:
            continue
        
        result = calculate_rnpv(base)
        rows.append({"假设": label, "rNPV($M)": f"{result.rnpv:.0f}",
                     "变化": f"{result.rnpv/base_rnpv-1:+.1%}" if var != 0 else "--"})
    
    return pd.DataFrame(rows)


def monte_carlo(asset: Asset, n_simulations: int = 5000,
                seed: int = 42) -> dict:
    """
    蒙特卡洛模拟：对 Peak Sales 和 PoS 采样，输出 rNPV 分布。
    
    - Peak Sales: Log-normal（log-mean = ln(peak_sales), sigma = 0.3）
    - PoS: Beta 分布（shape 参数由 PoS 决定，体现不确定性）
    """
    rng = np.random.default_rng(seed)
    
    # Log-normal for Peak Sales
    log_peak = np.log(asset.peak_sales)
    sigma_peak = 0.3
    sampled_sales = rng.lognormal(log_peak, sigma_peak, n_simulations)
    
    # Beta for PoS (alpha = PoS * 10 + 1, beta = (1-PoS) * 10 + 1)
    alpha = asset.pos * 10 + 1
    beta_val = (1 - asset.pos) * 10 + 1
    sampled_pos = rng.beta(alpha, beta_val, n_simulations)
    
    rnpvs = []
    for ps, pos in zip(sampled_sales, sampled_pos):
        a = Asset(
            name=asset.name,
            therapeutic_area=asset.therapeutic_area,
            phase=asset.phase,
            peak_sales=ps,
            launch_year=asset.launch_year,
            patent_expiry_year=asset.patent_expiry_year,
            pos_override=pos,
        )
        r = calculate_rnpv(a)
        rnpvs.append(r.rnpv)
    
    rnpvs = np.array(rnpvs)
    return {
        "asset": asset.name,
        "simulations": n_simulations,
        "mean": float(np.mean(rnpvs)),
        "median": float(np.median(rnpvs)),
        "p5": float(np.percentile(rnpvs, 5)),
        "p25": float(np.percentile(rnpvs, 25)),
        "p75": float(np.percentile(rnpvs, 75)),
        "p95": float(np.percentile(rnpvs, 95)),
    }
