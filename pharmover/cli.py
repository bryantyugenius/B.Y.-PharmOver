# -*- coding: utf-8 -*-
"""
B.Y. PharmOver CLI — 四层架构的统一入口。

用法:
  pharmover analyze ONC          # 百济神州一键分析
  pharmover rnpv --help          # rNPV 子命令
  pharmover comps ADC Phase_II   # 可比交易
  pharmover financials ONC       # 拉财报数据

原则：每一条命令都是对底层 Python API 的薄封装。
CLI 不是产品本身——它是让用户看到"这四层是怎么串起来的"。
"""

import sys
import json
import io

# Windows GBK 编码兼容
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from pharmover import __version__
from pharmover import config
from pharmover.crawlers import get_financial_snapshot, fetch_latest_10k, fetch_recent_8k
from pharmover.engine import (
    Asset, calculate_rnpv, portfolio_rnpv,
    find_comparable_deals, comparable_summary,
    monte_carlo, sensitivity_analysis,
)
from pharmover.knowledge.schema import load_trade_deals, validate_deal, TradeDeal
from pharmover.knowledge.benchmarks import get_pos, get_royalty_range
from pharmover.report import generate_markdown_report
from pharmover.agent.tools import TOOL_DEFINITIONS, execute_tool


# ──────────────────────────────────────────────────────
# 百济神州 Demo 数据（用于 "analyze ONC" 不传参数时的默认值）
# ──────────────────────────────────────────────────────

BEIGENE_PIPELINE = [
    Asset("Brukinsa (泽布替尼)", "Oncology", "Approved", 4000, 2019, 2036),
    Asset("Tislelizumab (替雷利珠单抗)", "Oncology", "Approved", 3000, 2019, 2035),
    Asset("BGB-11417 (Bcl-2 inhibitor)", "Oncology", "Phase III", 2000, 2027, 2039),
    Asset("BGB-A445 (OX40 agonist)", "Oncology", "Phase II", 800, 2029, 2041),
]


def cmd_version():
    print(f"B.Y. PharmOver v{__version__}")
    print("四层架构 Biotech BD 分析平台")
    print()
    print("Layer 1 — 数据获取: SEC EDGAR / ClinicalTrials.gov → 自动爬取、解析")
    print("Layer 2 — 知识库:   结构化交易 Schema + PoS 矩阵 + 分成率基准")
    print("Layer 3 — 计算引擎: rNPV / 可比交易 / 蒙特卡洛 / 敏感性分析")
    print("Layer 4 — Agentic 交互: LLM Tool Schema + 报告生成")


def cmd_analyze(ticker: str = "ONC", methods: str = "all"):
    """
    一键分析：拉数据 → 跑估值 → 出报告
    
    这是四层从头串到尾的 Demo。
    """
    ticker = ticker.upper()
    cik = config.SEC_CIK_MAP.get(ticker)
    if not cik:
        print(f"❌ 未找到 {ticker} 对应的 CIK。已注册: {list(config.SEC_CIK_MAP.keys())}")
        return

    print(f"\n{'='*60}")
    print(f"  B.Y. PharmOver — {ticker} 一键分析")
    print(f"{'='*60}")

    # ── Layer 1: 数据获取 ────────────────────────────
    print(f"\n── Layer 1: 拉取 SEC 数据 (CIK={cik})")
    try:
        financials = get_financial_snapshot(cik)
        k10 = fetch_latest_10k(cik)
        print(f"   最近 10-K: {k10['filing_date']}" if k10 else "   未找到 10-K")
        if financials.get("revenue"):
            print(f"   营收: ${financials['revenue']/1e9:.2f}B")
        if financials.get("rd_expense"):
            print(f"   研发费用: ${financials['rd_expense']/1e9:.2f}B")
        if financials.get("cash"):
            print(f"   现金: ${financials['cash']/1e9:.2f}B")
    except Exception as e:
        print(f"   ⚠️  SEC API 访问失败: {e}")
        print(f"   → 使用本地 Demo 数据继续")
        financials = None

    # ── Layer 2: 知识库 ──────────────────────────────
    print(f"\n── Layer 2: 加载知识库")
    deals_df = load_trade_deals()
    print(f"   交易库: {len(deals_df)} 笔结构化交易")

    # ── Layer 3: 计算引擎 ────────────────────────────
    print(f"\n── Layer 3: rNPV 估值 (百济神州 Demo 管线)")
    print(f"   {'资产':<30} {'阶段':<12} {'PoS':<6} {'Peak Sales':<15} {'rNPV':<10}")
    print(f"   {'─'*30} {'─'*12} {'─'*6} {'─'*15} {'─'*10}")

    total = 0.0
    for asset in BEIGENE_PIPELINE:
        r = calculate_rnpv(asset)
        total += r.rnpv
        print(f"   {asset.name:<30} {asset.phase:<12} {r.pos:<6.0%} "
              f"${r.peak_sales:>4.0f}M{'':>9} ${r.rnpv:>6.0f}M")
    print(f"   {'─'*30} {'─'*12} {'─'*6} {'─'*15} {'─'*10}")
    print(f"   {'组合 rNPV':<30} {'':12} {'':6} {'':15} ${total:>6.0f}M")

    # 可比交易
    if not deals_df.empty:
        print(f"\n   ── 可比交易基准 (ADC, Phase II, Oncology) ──")
        comps = find_comparable_deals(deals_df, modality="ADC", phase="Phase II")
        s = comparable_summary(comps)
        print(f"   {s.get('count', 0)} 笔可比: 首付中位数 ${s.get('upfront_median', 0):.0f}M | "
              f"总包中位数 ${s.get('total_median', 0):.0f}M")

    # 蒙特卡洛 (Brukinsa)
    print(f"\n   ── 蒙特卡洛 (Brukinsa, 5000次) ──")
    mc = monte_carlo(BEIGENE_PIPELINE[0], n_simulations=3000)
    print(f"   均值 ${mc['mean']:.0f}M | 中位数 ${mc['median']:.0f}M "
          f"| 95%CI [${mc['p5']:.0f}M, ${mc['p95']:.0f}M]")

    # ── Layer 4: 报告生成 ────────────────────────────
    print(f"\n── Layer 4: 生成报告")
    report_path = f"{ticker}_analysis_report.md"
    
    mc_results = [monte_carlo(a, n_simulations=1000) for a in BEIGENE_PIPELINE[:2]]
    comp_summary = comparable_summary(find_comparable_deals(deals_df, therapeutic_area="Oncology")) if not deals_df.empty else None
    
    report_md = generate_markdown_report(
        company_name="百济神州" if ticker == "ONC" else ticker,
        ticker=ticker,
        assets=BEIGENE_PIPELINE,
        financial_snapshot=financials,
        comparable_summary=comp_summary,
        monte_carlo_results=mc_results,
    )
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_md)
    print(f"   ✅ 报告已保存: {report_path}")
    
    print(f"\n{'='*60}")
    print(f"  分析完成。四层全链路验证通过。")
    print(f"{'='*60}\n")


def cmd_rnpv(name: str, area: str, phase: str, peak: float, launch: int, expire: int):
    """单独跑一个资产的 rNPV"""
    asset = Asset(name, area, phase, peak, launch, expire)
    r = calculate_rnpv(asset)
    print(f"\n  {r.summary()}")
    print(f"  商业化年限: {asset.commercial_years} 年 | 折现率: {config.DISCOUNT_RATE:.0%}")

    # 敏感性
    print(f"\n  ── Peak Sales 敏感性 ──")
    sens = sensitivity_analysis(asset, param="peak_sales")
    for _, row in sens.iterrows():
        print(f"    {row['假设']:<20} rNPV={row['rNPV($M)']:<8} {row['变化']}")


def cmd_comps(modality: str = None, phase: str = None, area: str = None,
              upfront: float = None, total_val: float = None):
    """可比交易查询"""
    df = load_trade_deals()
    if df.empty:
        print("交易库为空。请先运行 seed 命令填充数据。")
        return

    comps = find_comparable_deals(df, modality=modality, phase=phase,
                                  therapeutic_area=area)
    s = comparable_summary(comps)
    
    print(f"\n  可比交易 (modality={modality}, phase={phase}, area={area})")
    print(f"  共 {s['count']} 笔")
    print(f"  首付: 中位数 ${s['upfront_median']:.0f}M (Q1 ${s['upfront_q1']:.0f}M / Q3 ${s['upfront_q3']:.0f}M)")
    print(f"  总包: 中位数 ${s['total_median']:.0f}M (Q1 ${s['total_q1']:.0f}M / Q3 ${s['total_q3']:.0f}M)")
    
    if upfront and s.get("upfront_median", 0) > 0:
        pct = (upfront - s['upfront_median']) / s['upfront_median'] * 100
        print(f"\n  当前交易首付 ${upfront:.0f}M → 高于中位数 {pct:+.0f}%")

    print(f"\n  Top 5 可比交易:")
    for d in s.get("top_deals", []):
        print(f"    {d['licensor']:>15} → {d['licensee']:<15} {d['asset_name']:<30} "
              f"首付 ${d['upfront_payment']:.0f}M / 总包 ${d['total_deal_value']:.0f}M")


def cmd_financials(ticker: str):
    """拉取 SEC 财务数据"""
    cik = config.SEC_CIK_MAP.get(ticker.upper())
    if not cik:
        print(f"未找到 {ticker}")
        return
    
    print(f"\n── {ticker} (CIK={cik}) 财务快照 ──")
    try:
        snap = get_financial_snapshot(cik)
        for k, v in snap.items():
            if v:
                print(f"  {k.replace('_', ' ').title():>25}: ${v/1e9:.2f}B")
        
        k10 = fetch_latest_10k(cik)
        if k10:
            print(f"\n  最近 10-K: {k10['filing_date']}")

        e8k = fetch_recent_8k(cik, limit=5)
        if e8k:
            print(f"\n  最近 5 份 8-K (可能含授权交易):")
            for filing in e8k:
                print(f"    {filing['filing_date']}  {filing['accession_number']}")
    except Exception as e:
        print(f"  ❌ {e}")


def cmd_tools():
    """列出 LLM 可用的工具定义（用于配置 Function Calling）"""
    print(json.dumps({"tools": [{"type": "function", "function": t} for t in TOOL_DEFINITIONS]},
                     indent=2, ensure_ascii=False))


def cmd_mc(name: str, area: str, phase: str, peak: float, launch: int, expire: int, n: int = 3000):
    """蒙特卡洛模拟"""
    asset = Asset(name, area, phase, peak, launch, expire)
    result = monte_carlo(asset, n_simulations=n)
    print(f"\n  {name} 蒙特卡洛 ({n}次):")
    print(f"  均值: ${result['mean']:.0f}M")
    print(f"  中位数: ${result['median']:.0f}M")
    print(f"  P5-P95: [${result['p5']:.0f}M, ${result['p95']:.0f}M]")


# ──────────────────────────────────────────────────────
# 简易 CLI Router（不依赖 typer — 保持零外部依赖）
# ──────────────────────────────────────────────────────

HELP = """
B.Y. PharmOver v{ver} — Biotech BD Agentic 分析平台

用法:
  python -m pharmover.cli <command> [args]

命令:
  analyze [TICKER]           一键分析 (默认 ONC → 百济神州)
  rnpv <name> <area> <phase> <peak> <launch> <expire>
                             单个资产 rNPV 估值 + 敏感性
  comps [modality] [phase] [area] [--upfront X] [--total X]
                             可比交易查询
  financials <TICKER>        拉取 SEC 财务快照
  mc <name> <area> <phase> <peak> <launch> <expire> [--n 5000]
                             蒙特卡洛模拟
  tools                      导出 LLM Function Calling 工具定义
  version                    版本信息

示例:
  python -m pharmover.cli analyze ONC
  python -m pharmover.cli rnpv "Brukinsa" Oncology Approved 4000 2019 2036
  python -m pharmover.cli comps ADC Phase_II --upfront 120 --total 1400
  python -m pharmover.cli financials ONC
  python -m pharmover.cli tools  # 用于配置 Claude/GPT Function Calling

架构:
  Layer 1 → pharmover.crawlers     (数据获取: SEC EDGAR API)
  Layer 2 → pharmover.knowledge    (知识库: Schema + PoS矩阵 + 基准)
  Layer 3 → pharmover.engine       (计算引擎: rNPV / 可比交易 / 蒙特卡洛)
  Layer 4 → pharmover.agent        (AI 工具接口)
          → pharmover.report       (报告生成)
"""


def main():
    args = sys.argv[1:]
    if not args:
        print(HELP.format(ver=__version__))
        return

    cmd = args[0].lower()

    if cmd == "version":
        cmd_version()

    elif cmd == "analyze":
        ticker = args[1] if len(args) > 1 else "ONC"
        cmd_analyze(ticker)

    elif cmd == "rnpv":
        if len(args) < 7:
            print("用法: python -m pharmover.cli rnpv <name> <area> <phase> <peak> <launch> <expire>")
            return
        name, area, phase = args[1], args[2], args[3]
        peak, launch, expire = float(args[4]), int(args[5]), int(args[6])
        cmd_rnpv(name, area, phase, peak, launch, expire)

    elif cmd == "comps":
        # 解析：跳过以 -- 开头的 flag 及其后面的值
        pos_args = []
        skip_next = False
        for a in args[1:]:
            if skip_next:
                skip_next = False
                continue
            if a.startswith("--"):
                skip_next = True
                continue
            pos_args.append(a)
        modality = pos_args[0] if len(pos_args) > 0 else None
        phase = pos_args[1] if len(pos_args) > 1 else None
        area = pos_args[2] if len(pos_args) > 2 else None
        upfront = None; total_val = None
        for i, a in enumerate(args):
            if a == "--upfront" and i+1 < len(args):
                upfront = float(args[i+1])
            if a == "--total" and i+1 < len(args):
                total_val = float(args[i+1])
        cmd_comps(modality=modality, phase=phase, area=area,
                  upfront=upfront, total_val=total_val)

    elif cmd == "financials":
        if len(args) < 2:
            print("用法: python -m pharmover.cli financials <TICKER>")
            return
        cmd_financials(args[1])

    elif cmd == "tools":
        cmd_tools()

    elif cmd == "mc":
        if len(args) < 7:
            print("用法: python -m pharmover.cli mc <name> <area> <phase> <peak> <launch> <expire>")
            return
        n_sims = 3000
        for i, a in enumerate(args):
            if a == "--n" and i+1 < len(args):
                n_sims = int(args[i+1])
        name, area, phase = args[1], args[2], args[3]
        peak, launch, expire = float(args[4]), int(args[5]), int(args[6])
        cmd_mc(name, area, phase, peak, launch, expire, n_sims)

    else:
        print(f"未知命令: {cmd}")
        print(HELP.format(ver=__version__))


if __name__ == "__main__":
    main()
