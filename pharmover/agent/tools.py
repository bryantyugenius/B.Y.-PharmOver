# -*- coding: utf-8 -*-
"""
LLM Function Calling 工具定义

每个工具 = 一个 JSON Schema + 一个 Python 函数。
LLM 根据用户意图决定调哪个工具、传什么参数，
实际计算由你的确定性引擎执行——不是 AI 自由发挥。
"""

from pharmover.engine import (
    Asset, calculate_rnpv, portfolio_rnpv, comparable_summary, find_comparable_deals,
    monte_carlo, sensitivity_analysis,
)
from pharmover.knowledge.schema import load_trade_deals
from pharmover.knowledge.benchmarks import get_pos, get_royalty_range
from pharmover.crawlers import get_financial_snapshot, fetch_latest_10k
from pharmover import config


# ── Tool Schema 定义 ─────────────────────────────────

TOOL_DEFINITIONS = [
    {
        "name": "analyze_pipeline_asset",
        "description": "对单个管线资产做 rNPV 估值。需要资产名称、治疗领域、临床阶段、峰值销售额、上市时间和专利到期时间。",
        "parameters": {
            "type": "object",
            "properties": {
                "asset_name": {"type": "string", "description": "资产名称，如 Brukinsa"},
                "therapeutic_area": {"type": "string", "enum": list(config.POS_MATRIX.keys())},
                "phase": {"type": "string", "enum": ["Preclinical", "Phase I", "Phase II", "Phase III", "NDA/BLA", "Approved"]},
                "peak_sales": {"type": "number", "description": "峰值销售额，单位百万美元"},
                "launch_year": {"type": "integer", "description": "预计上市年份"},
                "patent_expiry_year": {"type": "integer", "description": "专利到期年份"},
            },
            "required": ["asset_name", "therapeutic_area", "phase", "peak_sales", "launch_year", "patent_expiry_year"],
        },
    },
    {
        "name": "compare_deal_to_market",
        "description": "检索历史可比交易，对比某笔交易的首付、总包、分成率在市场中的分位，回答'这笔 deal 贵不贵'。",
        "parameters": {
            "type": "object",
            "properties": {
                "modality": {"type": "string", "description": "模态，如 ADC / mAb / cell_therapy"},
                "phase": {"type": "string", "description": "临床阶段"},
                "therapeutic_area": {"type": "string", "description": "治疗领域，如 Oncology"},
                "current_upfront": {"type": "number", "description": "当前交易首付 ($M)"},
                "current_total": {"type": "number", "description": "当前交易总包 ($M)"},
            },
            "required": ["modality", "phase"],
        },
    },
    {
        "name": "get_financial_data",
        "description": "从 SEC EDGAR 获取公司最新财务数据（营收、研发费用、现金）。适用于所有美国上市 Biotech。",
        "parameters": {
            "type": "object",
            "properties": {
                "ticker": {"type": "string", "description": "股票代码，如 ONC"},
            },
            "required": ["ticker"],
        },
    },
    {
        "name": "run_monte_carlo",
        "description": "对管线资产做蒙特卡洛模拟，输出 rNPV 的概率分布（P5, P25, 中位数, P75, P95）。",
        "parameters": {
            "type": "object",
            "properties": {
                "asset_name": {"type": "string"},
                "therapeutic_area": {"type": "string"},
                "phase": {"type": "string"},
                "peak_sales": {"type": "number"},
                "launch_year": {"type": "integer"},
                "patent_expiry_year": {"type": "integer"},
                "n_simulations": {"type": "integer", "default": 5000},
            },
            "required": ["asset_name", "therapeutic_area", "phase", "peak_sales", "launch_year", "patent_expiry_year"],
        },
    },
    {
        "name": "get_pos",
        "description": "查询特定治疗领域 × 临床阶段的成功概率（PoS）。",
        "parameters": {
            "type": "object",
            "properties": {
                "therapeutic_area": {"type": "string"},
                "phase": {"type": "string"},
            },
            "required": ["therapeutic_area", "phase"],
        },
    },
]


# ── Tool 执行函数 ────────────────────────────────────

def execute_tool(tool_name: str, params: dict) -> str:
    """
    根据 LLM 发过来的 tool_name + params，调对应的 Python 函数，
    返回格式化的文本结果。
    """
    if tool_name == "analyze_pipeline_asset":
        asset = Asset(
            name=params["asset_name"],
            therapeutic_area=params["therapeutic_area"],
            phase=params["phase"],
            peak_sales=params["peak_sales"],
            launch_year=params["launch_year"],
            patent_expiry_year=params["patent_expiry_year"],
        )
        r = calculate_rnpv(asset)
        return r.summary()

    elif tool_name == "compare_deal_to_market":
        df = load_trade_deals()
        if df.empty:
            return "交易数据库为空，无法对比。"
        comps = find_comparable_deals(df, modality=params.get("modality"),
                                      phase=params.get("phase"),
                                      therapeutic_area=params.get("therapeutic_area"))
        summary = comparable_summary(comps)
        lines = [f"找到 {summary['count']} 笔可比交易：",
                 f"  首付中位数: ${summary['upfront_median']:.0f}M (Q1 ${summary['upfront_q1']:.0f}M / Q3 ${summary['upfront_q3']:.0f}M)",
                 f"  总包中位数: ${summary['total_median']:.0f}M (Q1 ${summary['total_q1']:.0f}M / Q3 ${summary['total_q3']:.0f}M)"]
        
        if "current_upfront" in params:
            upfront = params["current_upfront"]
            median = summary["upfront_median"]
            pct = (upfront - median) / median * 100 if median else 0
            lines.append(f"  当前首付 ${upfront:.0f}M vs 中位数 ${median:.0f}M ({pct:+.0f}%)")
        if "current_total" in params:
            total = params["current_total"]
            median = summary["total_median"]
            pct = (total - median) / median * 100 if median else 0
            lines.append(f"  当前总包 ${total:.0f}M vs 中位数 ${median:.0f}M ({pct:+.0f}%)")
        
        lines.append("  top 5 可比交易:")
        for d in summary.get("top_deals", []):
            lines.append(f"    {d['licensor']} → {d['licensee']}: {d['asset_name']} "
                         f"首付 ${d['upfront_payment']:.0f}M / 总包 ${d['total_deal_value']:.0f}M")
        return "\n".join(lines)

    elif tool_name == "get_financial_data":
        ticker = params["ticker"]
        cik = config.SEC_CIK_MAP.get(ticker.upper())
        if not cik:
            return f"未找到 {ticker} 的 CIK 映射"
        try:
            snap = get_financial_snapshot(cik)
            k10 = fetch_latest_10k(cik)
            lines = [f"{ticker} 财务快照：",
                     f"  营收: ${snap['revenue']/1e9:.1f}B" if snap.get("revenue") else "  营收: N/A",
                     f"  R&D费用: ${snap['rd_expense']/1e9:.1f}B" if snap.get("rd_expense") else "  R&D费用: N/A",
                     f"  现金: ${snap['cash']/1e9:.1f}B" if snap.get("cash") else "  现金: N/A"]
            if k10:
                lines.append(f"  最近10-K: {k10['filing_date']}")
            return "\n".join(lines)
        except Exception as e:
            return f"获取 {ticker} 财务数据失败: {e}"

    elif tool_name == "run_monte_carlo":
        asset = Asset(
            name=params["asset_name"],
            therapeutic_area=params["therapeutic_area"],
            phase=params["phase"],
            peak_sales=params["peak_sales"],
            launch_year=params["launch_year"],
            patent_expiry_year=params["patent_expiry_year"],
        )
        mc = monte_carlo(asset, n_simulations=params.get("n_simulations", 5000))
        return (f"蒙特卡洛模拟 ({mc['simulations']}次):\n"
                f"  均值: ${mc['mean']:.0f}M\n"
                f"  中位数: ${mc['median']:.0f}M\n"
                f"  95% 置信区间: [${mc['p5']:.0f}M, ${mc['p95']:.0f}M]")

    elif tool_name == "get_pos":
        pos = get_pos(params["therapeutic_area"], params["phase"])
        return f"{params['therapeutic_area']} × {params['phase']} 的 PoS = {pos:.0%}"

    else:
        return f"未知工具: {tool_name}"
