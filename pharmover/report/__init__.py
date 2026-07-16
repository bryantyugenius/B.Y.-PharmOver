# -*- coding: utf-8 -*-
"""
Layer 4: 报告生成器

最简单的实现：Markdown 模板填充。
后续可升级为 Jinja2 + WeasyPrint → PDF。
"""

from datetime import datetime
from pharmover.engine import Asset, calculate_rnpv, portfolio_rnpv


def generate_markdown_report(company_name: str, ticker: str,
                             assets: list[Asset],
                             financial_snapshot: dict = None,
                             comparable_summary: dict = None,
                             monte_carlo_results: list[dict] = None) -> str:
    """
    生成 Markdown 格式的 BD 分析报告。
    
    这个模板可以直接被 Obsidian 渲染，
    也可以用 pandoc 转成 PDF。
    """
    
    # ── Header ───────────────────────────────────────
    report = [
        f"# {company_name} ({ticker}) — BD 管线估值分析",
        f"> 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"> 工具: B.Y. PharmOver v0.1 (开源 Biotech BD 分析平台)",
        "",
        "---",
        "",
        "## 免责声明",
        "",
        "本报告基于公开数据（SEC EDGAR / ClinicalTrials.gov）自动生成。",
        "所有估值参数（折现率、PoS 矩阵、爬坡假设）均为行业标准默认值，",
        "**不构成投资建议**。用户应自行验证数据并调整假设。",
        "",
        "---",
        "",
    ]

    # ── 财务概览 ──────────────────────────────────────
    if financial_snapshot:
        report.append("## 1. 财务概览")
        report.append("")
        report.append("| 指标 | 数值 |")
        report.append("|:---|---:|")
        for k, v in financial_snapshot.items():
            if v is None:
                continue
            if isinstance(v, (int, float)):
                report.append(f"| {k.replace('_', ' ').title()} | ${v/1e9:.2f}B |")
            else:
                report.append(f"| {k.replace('_', ' ').title()} | {v} |")
        report.append("")
        report.append("---")
        report.append("")

    # ── 管线估值 ──────────────────────────────────────
    report.append("## 2. 管线 rNPV 估值")
    report.append("")
    report.append("### 估值假设")
    report.append("")
    report.append("| 参数 | 数值 |")
    report.append("|:---|---:|")
    report.append("| 折现率 (WACC) | 11.0% |")
    report.append("| 毛利率 | 85% (COGS 15%) |")
    report.append("| SG&A | 25% |")
    report.append("| 税率 | 15% |")
    report.append("| 专利商业生命 | 12 年 |")
    report.append("| 销售爬坡 | Y1:30% / Y2:65% / Y3:85% / Y4+:100% |")
    report.append("")
    report.append("### 逐资产分析")
    report.append("")
    
    total_rnpv = 0.0
    for asset in assets:
        r = calculate_rnpv(asset)
        total_rnpv += r.rnpv
        
        report.append(f"#### {asset.name}")
        report.append("")
        report.append(f"| 维度 | 数值 |")
        report.append(f"|:---|---:|")
        report.append(f"| 治疗领域 | {asset.therapeutic_area} |")
        report.append(f"| 临床阶段 | {asset.phase} |")
        report.append(f"| PoS | {r.pos:.0%} |")
        report.append(f"| 峰值销售额 | ${r.peak_sales:.0f}M |")
        report.append(f"| 预计上市 | {asset.launch_year} |")
        report.append(f"| 专利到期 | {asset.patent_expiry_year} |")
        report.append(f"| 商业化年限 | {asset.commercial_years} 年 |")
        report.append(f"| **未调整 NPV** | **${r.npv_unadjusted:.0f}M** |")
        report.append(f"| **风险调整 rNPV** | **${r.rnpv:.0f}M** |")
        report.append("")

    # ── 组合汇总 ──────────────────────────────────────
    report.append("### 组合汇总")
    report.append("")
    df = portfolio_rnpv(assets)
    # 兼容：有 tabulate 用 to_markdown，没有则手动画表
    try:
        report.append(df.to_markdown(index=False))
    except ImportError:
        report.append("| 资产 | 适应症 | 阶段 | PoS | 峰值销售($M) | 未调整NPV($M) | rNPV($M) |")
        report.append("|:---|---:|---:|---:|---:|---:|---:|")
        for _, row in df.iterrows():
            report.append(f"| {row['资产']} | {row['适应症']} | {row['阶段']} | {row['PoS']} | {row['峰值销售($M)']} | {row['未调整NPV($M)']} | {row['rNPV($M)']} |")
    report.append("")

    # ── 可比交易 ──────────────────────────────────────
    if comparable_summary and comparable_summary.get("count", 0) > 0:
        report.append("---")
        report.append("")
        report.append("## 3. 可比交易基准")
        report.append("")
        s = comparable_summary
        report.append(f"- 可比交易数量: {s['count']}")
        report.append(f"- 首付中位数: ${s['upfront_median']:.0f}M")
        report.append(f"- 总包中位数: ${s['total_median']:.0f}M")
        report.append("")

    # ── 蒙特卡洛 ──────────────────────────────────────
    if monte_carlo_results:
        report.append("---")
        report.append("")
        report.append("## 4. 蒙特卡洛模拟")
        report.append("")
        for mc in monte_carlo_results:
            report.append(f"### {mc['asset']}")
            report.append("")
            report.append(f"| 分位数 | rNPV |")
            report.append(f"|:---|---:|")
            report.append(f"| P5 (悲观) | ${mc['p5']:.0f}M |")
            report.append(f"| P25 | ${mc['p25']:.0f}M |")
            report.append(f"| 中位数 | ${mc['median']:.0f}M |")
            report.append(f"| 均值 | ${mc['mean']:.0f}M |")
            report.append(f"| P75 | ${mc['p75']:.0f}M |")
            report.append(f"| P95 (乐观) | ${mc['p95']:.0f}M |")
            report.append("")

    # ── 数据来源 ──────────────────────────────────────
    report.append("---")
    report.append("")
    report.append("## 5. 数据来源")
    report.append("")
    report.append("- **SEC EDGAR**: 10-K / 10-Q / 8-K (XBRL 标准化数据) → `pharmover.crawlers.sec`")
    report.append("- **PoS 矩阵**: BIO Industry Report (年度更新) → `pharmover.knowledge.benchmarks.pos_matrix`")
    report.append("- **分成率基准**: 公开交易条款提取 + 行业报告聚合 → `pharmover.knowledge.benchmarks.royalty_benchmarks`")
    report.append("- **可比交易库**: 公开 SEC 8-K 公告人工标注 → `data/trade_deals.csv`")
    report.append("")
    report.append("*所有计算逻辑均为纯 Python 代码，可审计、可复现。*")
    report.append("")
    report.append(f"*报告由 B.Y. PharmOver v0.1 自动生成 | {datetime.now().strftime('%Y-%m-%d')}*")

    return "\n".join(report)


def save_report(content: str, path: str = "report.md"):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path
