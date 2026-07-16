# -*- coding: utf-8 -*-
"""
交易数据 Schema 定义 + 校验

这是别人抄不走的部分——每个字段都是读了 50 份真实 License Agreement
之后归纳出来的，不是"想"出来的。
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
import csv
import os
import pandas as pd

from pharmover import config


class Modality(str, Enum):
    SMALL_MOLECULE = "small_molecule"
    MAB = "mAb"
    ADC = "ADC"
    BISPECIFIC = "bispecific"
    CELL_THERAPY = "cell_therapy"
    GENE_THERAPY = "gene_therapy"
    mRNA = "mRNA"
    PEPTIDE = "peptide"
    RDC = "RDC"
    PROTAC = "PROTAC"


class DealPhase(str, Enum):
    PRECLINICAL = "Preclinical"
    PHASE_I = "Phase I"
    PHASE_II = "Phase II"
    PHASE_III = "Phase III"
    NDA_BLA = "NDA/BLA"
    APPROVED = "Approved"


class Territory(str, Enum):
    GLOBAL = "global"
    EX_US = "ex-US"
    EX_CHINA = "ex-China"
    ASIA_PACIFIC = "Asia-Pacific"
    GREATER_CHINA = "Greater_China"
    US_ONLY = "US_only"


# ── 交易数据 Schema ──────────────────────────────────

@dataclass
class TradeDeal:
    """一笔 BD 授权交易的结构化表示"""
    trade_id: str
    announcement_date: str           # YYYY-MM-DD
    licensor: str                    # 授权方
    licensee: str                    # 被授权方
    asset_name: str                  # 资产名称
    modality: Modality
    target: str                      # 靶点/机制
    indication: str                  # 适应症
    therapeutic_area: str            # 治疗领域 (Oncology/Neuroscience/...)
    phase_at_deal: DealPhase
    upfront_payment: float           # 首付 ($M)
    total_deal_value: float          # 总包 ($M)
    equity_investment: float = 0.0   # 股权投资 ($M)
    royalty_rate_low: float = 0.0    # 分成率下限 (%)
    royalty_rate_high: float = 0.0   # 分成率上限 (%)
    territory: Territory = Territory.GLOBAL
    exclusivity: bool = True
    co_dev_option: bool = False
    co_commercialization: bool = False
    source_filing_url: str = ""

    def to_row(self) -> dict:
        """转为 CSV 行"""
        return {
            "trade_id": self.trade_id,
            "announcement_date": self.announcement_date,
            "licensor": self.licensor,
            "licensee": self.licensee,
            "asset_name": self.asset_name,
            "modality": self.modality.value,
            "target": self.target,
            "indication": self.indication,
            "therapeutic_area": self.therapeutic_area,
            "phase_at_deal": self.phase_at_deal.value,
            "upfront_payment": self.upfront_payment,
            "total_deal_value": self.total_deal_value,
            "equity_investment": self.equity_investment,
            "royalty_rate_low": self.royalty_rate_low,
            "royalty_rate_high": self.royalty_rate_high,
            "territory": self.territory.value,
            "exclusivity": self.exclusivity,
            "co_dev_option": self.co_dev_option,
            "co_commercialization": self.co_commercialization,
            "source_filing_url": self.source_filing_url,
        }


# ── 校验规则 ────────────────────────────────────────

def validate_deal(deal: TradeDeal) -> list[str]:
    """校验一笔交易数据，返回错误列表（空列表 = 通过）"""
    errors = []
    if deal.upfront_payment < 0:
        errors.append("upfront_payment 不能为负数")
    if deal.total_deal_value < deal.upfront_payment:
        errors.append("total_deal_value 小于 upfront_payment")
    if deal.royalty_rate_high > 30:
        errors.append(f"分成率上限 {deal.royalty_rate_high}% 异常（行业通常 ≤30%）")
    if deal.royalty_rate_low > deal.royalty_rate_high:
        errors.append("分成率下限 > 上限")
    if not deal.announcement_date:
        errors.append("缺少公告日期")
    if not deal.licensor or not deal.licensee:
        errors.append("缺少交易方信息")
    return errors


# ── 数据加载 ────────────────────────────────────────

def load_trade_deals(path: str = None) -> pd.DataFrame:
    """从 CSV 加载结构化交易库"""
    path = path or config.TRADE_DEALS_CSV
    if not os.path.exists(path):
        return pd.DataFrame()
    df = pd.read_csv(path)
    return df
