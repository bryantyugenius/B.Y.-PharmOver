# B.Y. Pharma

### 开源生物医药 BD Agentic 分析平台

<p>
  <a href="https://github.com/bryantyugenius/B.Y.-Pharma/stargazers">
    <img src="https://img.shields.io/github/stars/bryantyugenius/B.Y.-Pharma?style=social" alt="GitHub Stars" />
  </a>
  <a href="https://github.com/bryantyugenius/B.Y.-Pharma/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" />
  </a>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/python-3.10%2B-green.svg" alt="Python 3.10+" />
  </a>
  <a href="https://pypi.org/project/pharmover/">
    <img src="https://img.shields.io/pypi/v/pharmover.svg" alt="PyPI Version" />
  </a>
  <a href="https://pypi.org/project/pharmover/">
    <img src="https://img.shields.io/pypi/dm/pharmover.svg" alt="PyPI Downloads" />
  </a>
</p>

<p>
  <a href="./README.md">English</a> | <b>简体中文</b>
</p>

---

> **定位**：把药企 BD 团队每年花 $100K+ 找咨询公司做的那套交易分析和管线估值，变成一个透明、可复现、可定制的开源工具。
>
> **对标**：QuantLib（开源量化定价库）× BioCentury（BD 行业情报标准），走开源垂直分析框架路线，不走商业 SaaS 路线。

---

## B.Y. Pharma 是什么？

B.Y. Pharma 是一个四层开源平台，用于 AI 辅助的生物医药资产估值和交易分析。它把公开数据获取、结构化领域知识、确定性估值计算和 LLM 导航整合成一条可审计的流水线。

```
┌──────────────────────────────────────┐
│  第四层：Agentic 导航层（AI）         │  ← Claude/GPT 函数调用
│  · 理解用户意图，路由到工具           │     AI 不计算，只呈现
│  · 解释数据来源，不下判断             │     可追溯的结果
├──────────────────────────────────────┤
│  第三层：计算引擎（确定性）           │  ← numpy / scipy / pandas
│  · rNPV · DCF · 可比交易 · 先例交易   │     所有输出可复现
│  · 敏感性分析 · 蒙特卡洛              │
├──────────────────────────────────────┤
│  第二层：结构化知识库                 │  ← 自建领域 schema
│  · 300+ 结构化交易记录               │     25 字段交易 schema
│  · PoS 矩阵 · 分成率基准             │     UMLS 适应症本体
│  · 可比估值倍数                      │
├──────────────────────────────────────┤
│  第一层：数据获取层                   │  ← SEC EDGAR / HKEX / ClinicalTrials
│  · 自动抓取 filings                  │     公开数据，来源可追溯
│  · PDF 解析 · XBRL 提取              │
└──────────────────────────────────────┘
```

**B.Y. Pharma 的每一条结论背后，都有可追溯的 SEC filing URL 和可审计的 Python 代码。**

---

## B.Y. Pharma 不是什么

| 我们不是 | 为什么 |
|:---|:---|
| **Bloomberg Terminal** | 没有实时行情，不做新闻聚合 |
| **Cortellis / EvaluatePharma** | 没有 30 年专有数据库，不卖封闭数据 |
| **Ferma / Ambrosia（AI 新贵）** | 不做黑箱分析——所有计算可审计 |
| **LLM Wrapper** | AI 只是导航层，分析引擎是确定性代码 |

---

## 快速开始

### 安装

```bash
pip install pharmover
```

### 运行完整分析

```bash
# 分析百济神州（NASDAQ: ONC）
pharmover analyze ONC

# 单资产 rNPV
pharmover rnpv --asset BGB-11417 --phase Phase_II --peak-sales 2200

# ADC Phase II 可比交易查询
pharmover comps --modality ADC --phase Phase_II
```

### 在 Python 中使用

```python
from pharmover.valuation import rNPV

engine = rNPV(discount_rate=0.11)
engine.add_asset(
    name="BGB-11417",
    phase="Phase II",
    peak_sales=2200,
    launch_year=2030,
    patent_expiry=2040,
)
result = engine.calculate()
print(result)
```

---

## 核心特性

- **全链路自动化**：公开数据 → 结构化报告，0 手工步骤
- **方法论透明**：每一行计算都是可审计的 Python 代码，不是"AI 说了算"
- **多源数据**：SEC EDGAR、港交所披露易、ClinicalTrials.gov
- **知识库驱动**：自建 300+ 结构化交易记录和领域基准
- **可定制**：修改参数、替换数据源、扩展自己的资产
- **即装即用**：`pip install` 即可运行，面向中国 biotech 和全球学术用户

---

## 架构

```
B.Y. Pharma/
│
├── pharmover/                    # 核心包
│   ├── crawlers/                 # SEC、HKEX、ClinicalTrials
│   ├── parsers/                  # LLM 辅助解析
│   ├── knowledge/                # Schema、基准、本体
│   ├── valuation/                # rNPV、DCF、可比交易、蒙特卡洛
│   ├── agent/                    # LangChain 函数调用
│   └── cli.py                    # Typer CLI
│
├── data/                         # 本地缓存（gitignored）
├── examples/                     # Jupyter 示例
├── tests/                        # pytest 测试
├── paper/                        # JOSS 论文和参考文献
├── pyproject.toml
├── LICENSE                       # MIT
└── README.md
```

---

## 目标用户

| 用户群体 | 当前痛点 | B.Y. Pharma 价值 |
|:---|:---|:---|
| 小型 biotech | 没有内部 BD 团队，咨询公司贵 | 免费、可安装的工具包 |
| 高校技术转移办公室（TTO） | Excel 模型零散，不可复现 | 标准化、可复现的方法论 |
| 医疗投资人 | 年费 $5 万+ 的专有数据库 | 快速、可审计的筛选框架 |
| License-out 公司 | 没有独立定价参照 | 市场水平的交易参照 |

---

## 路线图

| 阶段 | 时间 | 重点 | 交付 |
|:---|:---|:---|:---|
| 0. 脚手架 | 已完成 | 包结构、CLI、测试 | `pharmover --help` 可运行 |
| 1. 数据获取 | 已完成 | SEC、HKEX、ClinicalTrials | `pharmover fetch ONC` 可运行 |
| 2. 解析层 | 进行中 | LLM 辅助管线与交易条款提取 | 10-K → 结构化管线表 |
| 3. 估值引擎 | 已完成 | rNPV、DCF、可比交易、蒙特卡洛 | 管线 CSV → rNPV + 龙卷风图 |
| 4. 报告生成 | 已完成 | PDF + HTML 看板 | `pharmover analyze ONC` |
| 5. 基准扩展 | 下一步 | 扩展至全球 Top 100 药企 | 跨公司可比分析与长期追踪 |
| 6. 社区建设 | 下一步 | JOSS 投稿、外部贡献 | 发表论文 + 稳定版 release |

---

## 贡献

欢迎提交 issue、功能请求和 pull request。参见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

---

## 许可证

[MIT License](./LICENSE) — 免费用于商业和学术用途。

---

## 引用

如果你在你的研究中使用 B.Y. Pharma，请引用：

```bibtex
@misc{pharmover2026,
  author = {B.Y.},
  title = {B.Y. Pharma: An Open-Source Multi-Agent Framework for Biopharma Asset Valuation and Deal Analytics},
  year = {2026},
  url = {https://github.com/bryantyugenius/B.Y.-Pharma},
  note = {Open source software, MIT License}
}
```

---

*为透明的生物医药估值而建。由公开数据和确定性计算驱动。*
