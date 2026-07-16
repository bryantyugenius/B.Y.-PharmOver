---
tags: [BD实战, Python, 开源工具, 管线估值, 交易分析, Agentic Analytics]
created: 2026-07-15
updated: 2026-07-17
status: v0.1 Prototype — 4-Layer Architecture End-to-End / 四层架构全链路可用
---

# B.Y. PharmOver: Biotech BD Agentic Analytics Platform / 生物医药BD Agentic分析平台

[English](#english) | [中文](#中文)

---

<a name="english"></a>

## English

> **Positioning / 定位**: Transform the $100K+/yr consulting workflow that biopharma BD teams rely on — deal analysis & pipeline valuation — into a transparent, reproducible, open-source toolkit.
>
> **Benchmark / 对标**: QuantLib (open-source quantitative pricing library) × BioCentury (BD intelligence standard). Vertical open-source analytics framework — not commercial SaaS.

---

### What B.Y. PharmOver Is NOT / 不是什么

| We are NOT / 我们不是 | Why / 为什么 |
|:---|:---|
| **Bloomberg Terminal** | No real-time market data, no news aggregation |
| **Cortellis / EvaluatePharma** | No 30-year proprietary database, not selling closed data |
| **Ferma / Ambrosia (AI startups)** | No black-box AI analysis — every calculation is auditable |
| **LLM Wrapper** | AI is just the navigation layer; your code is the deterministic analytics |

### What B.Y. PharmOver IS / 是什么

```
Open-Source BD Analytics = Self-built Knowledge Base + Deterministic Compute + AI Navigation
开源 BD 分析框架 = 自建知识库 + 确定性计算引擎 + AI 导航层

┌──────────────────────────────────────┐
│  Layer 4: Agentic Navigation (AI)     │  ← Claude/GPT API, no model training
│  · Understand user intent, route to   │     不训模型，只做导航
│    correct analysis module             │
│  · Explain data sources, provide      │
│    context — never replace judgment   │
├──────────────────────────────────────┤
│  Layer 3: Compute Engine (Deterministic)│ ← numpy/scipy/pandas
│  · rNPV / DCF / Comp Deals / Monte Carlo│
│  · All calculations reproducible,      │
│    auditable / 所有计算可复现、可审计  │
├──────────────────────────────────────┤
│  Layer 2: Knowledge Base (Core Asset) │  ← Self-built structured DB
│  · 300+ structured deal records       │     自建结构化数据库
│  · Clinical PoS matrix / Royalty      │
│    benchmarks / Comp multiples        │
├──────────────────────────────────────┤
│  Layer 1: Data Acquisition (Auto)     │  ← LlamaParse/Crawl4AI/edgartools
│  · SEC EDGAR / HKEX / ClinicalTrials  │
│  · Auto crawl, parse, ingest          │
└──────────────────────────────────────┘
```

### Core Logic / 核心逻辑

Three things biopharma BD analysts do manually every day: review pipelines, run valuations, track deals. B.Y. PharmOver connects these three into an automated pipeline — not to replace analyst judgment, but to give analysts the best tools and reference framework.

大药企 BD 分析师每天手工做的三件事：看管线、算估值、追交易。B.Y. PharmOver 把这三件事连成一条自动化流水线——但不是替代分析师下判断，而是让分析师拥有最好的判断工具和参照系。

```
Input / 输入: Ticker (e.g., ONC / 09926)
         │
  ┌──────┼──────┐
  ▼      ▼      ▼
SEC    HKEX   Clinical
EDGAR  披露易  Trials.gov
  │      │      │
  └──────┼──────┘
         ▼
    ┌─────────┐
    │ Parser  │  LLM-Assisted / LLM 辅助解析
    │ Pipeline │  10-K → Structured pipeline table
    │ Financial│  XBRL → Revenue/Expense
    │ Deals    │  8-K PDF → Deal terms JSON
    └────┬────┘
         ▼
    ┌─────────┐
    │Valuation│
    │ rNPV    │  Risk-Adjusted Net Present Value
    │ DCF     │  Discounted Cash Flow
    │ Comps   │  Comparable Company Analysis
    │ Precedent│  Precedent Transaction Analysis
    └────┬────┘
         ▼
    ┌─────────┐
    │ Report  │
    │ PDF     │  Auto-generated analysis report
    │ HTML    │  Interactive dashboard
    └─────────┘

Output / 输出: BD-grade Analysis Report + Interactive Dashboard
              一份 BD 级分析报告 + 交互式 Dashboard
```

---

### Why B.Y. PharmOver / 为什么做这个

#### Market Gap / 市场空白

Cortellis sells data ($50K+/yr). Ferma sells AI conclusions (black box). DealForma sells deal databases (query only).

Cortellis 卖数据（$50K+/年）、Ferma 卖 AI 结论（黑箱）、DealForma 卖交易库（只有查询）。

**No one is doing this / 没有人做这件事**: Turning BD analytics methodology into a transparent, reproducible, programmable open-source toolkit. 把 BD 分析方法论变成一个透明、可复现、可编程的开源工具。

#### What B.Y. PharmOver Brings / B.Y. PharmOver 的含金量

- **End-to-End Automation / 全链路自动化**: Public data → Analysis report, zero manual steps. 从公开数据到分析报告，0 手工步骤。
- **Transparent Methodology / 方法论透明**: Every line of computation is auditable Python code — not "AI says so". 每一行计算逻辑都是可审计的 Python 代码——不是"AI 说了算"。
- **Knowledge-Driven / 知识库驱动**: Self-built 300+ structured deal records, continuously expanding with each version. 自建的 300+ 笔结构化交易数据，随着版本迭代持续扩充。
- **Customizable / 可定制**: Users can modify code directly or extend the framework with their own data. 用户可以直接改代码，也可以在自己的数据上扩展框架。
- **Portable / 可传播**: `pip install pharmover` — one command to run. Open on GitHub for China's biotech community. `pip install pharmover` 一条命令跑通，放到 GitHub 上中国 Biotech 圈从业者即装即用。

#### Why Not Just ChatGPT? / 为什么不直接用 ChatGPT

ChatGPT can discuss BD concepts, but it cannot / ChatGPT 能聊 BD 概念，但它：
- Know Beigene's latest 10-K Brukinsa peak sales assumptions. 不知道百济最新 10-K 里泽布替尼的 Peak Sales 假设。
- Compute a sensitivity-analysis-backed rNPV. 算不出一个带敏感性分析的 rNPV。
- Give you "top 5 comparable deal term benchmarks for this ADC deal." 给不出"跟这笔 ADC 交易最相似的 5 笔先例交易条款对比表"。
- Its answers lack traceable data sources and reproducible computation paths. 它的回答没有可追溯的数据源和可复现的计算路径。

**Every B.Y. PharmOver conclusion is backed by a traceable SEC filing URL and auditable Python code.**
**B.Y. PharmOver 每一条结论背后，都有可追溯的 SEC filing URL 和可审计的 Python 代码。**

---

### Tech Stack / 核心技术选型

| Layer / 层级 | Stack / 技术 | Why / 选型理由 |
|:---|:---|:---|
| **Crawler / 爬虫** | `sec-edgar-downloader` | De facto standard for SEC EDGAR access |
| | `playwright` | HKEX heavily JS-rendered, requests can't handle |
| | `requests` | ClinicalTrials.gov REST API returns JSON |
| **Parser / 解析** | `beautifulsoup4` + `lxml` | SEC 10-K is HTML, pipeline info in tables |
| | `pandas` + `openpyxl` | Tabular data processing |
| | `openai` / Local LLM | Unstructured text → Structured pipeline data (core capability / 核心能力) |
| | `xbrl` / `arelle` | Parse XBRL standardized financials |
| | `pymupdf` / `pdfplumber` | Parse license agreement PDFs from 8-K exhibits |
| **Valuation / 估值** | `numpy` + `pandas` | Computation engine |
| | `scipy` | Monte Carlo (PoS & Peak Sales probability distributions) |
| **Viz / 可视化** | `matplotlib` + `seaborn` | Tornado charts, waterfall, pipeline Gantt |
| | `plotly` | Interactive HTML dashboard |
| **Report / 报告** | `jinja2` | Template engine, data → HTML |
| | `weasyprint` | HTML → PDF rendering |
| **CLI** | `typer` | Modern argparse alternative, auto-generates `--help` |

---

### Architecture / 技术架构

```
B.Y. PharmOver/
│
├── pharmover/                       # Core Package / 核心包
│   ├── __init__.py
│   │
│   ├── crawlers/                   # Layer 1: Data Acquisition / 数据获取
│   │   ├── sec.py                  # SEC EDGAR auto-download
│   │   ├── hkex.py                 # HKEX (Playwright)
│   │   ├── ct_gov.py              # ClinicalTrials.gov REST API
│   │   └── news.py                # FierceBiotech/Endpoints RSS
│   │
│   ├── parsers/                    # Layer 1.5: Parsing ★ Hardest / 最难
│   │   ├── pipeline.py             # 10-K HTML → Structured pipeline table (LLM-assisted)
│   │   ├── financials.py           # XBRL financials parsing
│   │   ├── deals.py               # 8-K PDF → Deal terms extraction (LLM-assisted)
│   │   └── prompts.py             # LLM prompt templates
│   │
│   ├── valuation/                  # Layer 3: Valuation Engine / 估值引擎
│   │   ├── rnpv.py                 # Risk-Adjusted Net Present Value
│   │   ├── dcf.py                  # Discounted Cash Flow
│   │   ├── comps.py               # Comparable Company (P/S, EV/Revenue)
│   │   ├── precedents.py          # Precedent Transaction DB + comparison
│   │   └── sensitivity.py         # Sensitivity + Tornado + Monte Carlo
│   │
│   ├── report/                     # Report Generation / 报告生成
│   │   ├── pdf_generator.py        # Jinja2 + WeasyPrint → PDF
│   │   ├── dashboard.py           # Plotly → Interactive HTML
│   │   └── templates/
│   │
│   ├── cli.py                      # CLI entrypoint (typer)
│   └── config.py                   # Global config + constants
│
├── data/                           # Local cache (gitignored)
│   ├── sec_filings/
│   ├── pipelines/
│   ├── financials/
│   └── deals/
│
├── examples/                       # Jupyter Notebooks
│   ├── 01_beigene_full_analysis.ipynb    # BeiGene full analysis / 百济神州完整分析
│   ├── 02_kangfang_rnpv.ipynb            # Akeso rNPV / 康方生物 rNPV
│   └── 03_cross_company_comps.ipynb      # Cross-company comps / 跨公司可比分析
│
├── tests/
│   ├── test_core.py
│   └── run_smoke.py
│
├── requirements.txt
├── pyproject.toml
├── README.md
├── LICENSE                         # MIT
└── .gitignore
```

---

### Module Details / 模块详解

#### 1. Crawlers / 数据获取层

**sec.py — SEC EDGAR**

```python
# Dual approach / 两个方案并行

# Option A: sec-edgar-downloader (primary / 主力)
from sec_edgar_downloader import Downloader
dl = Downloader("data/sec_filings")
dl.get("10-K", "0001042047", limit=10)   # BeiGene 10-K / 百济
dl.get("8-K", "0001042047", limit=50)    # Includes all licensing deals / 含所有授权交易

# Option B: Direct SEC JSON API (faster, bypass library limits / 更快)
import requests
url = "https://data.sec.gov/submissions/CIK0001042047.json"
headers = {"User-Agent": "B.Y.PharmOver/0.1 (your@email.com)"}
data = requests.get(url, headers=headers).json()
```

SEC EDGAR has rate limits (10 req/s). Add rate limiter in `config.py`.

**hkex.py — HKEX / 港交所披露易**

```python
# Key challenge: JS-heavy rendering → must use Playwright
# 核心难点：页面重 JS 渲染 → 必须用 Playwright
from playwright.sync_api import sync_playwright

def search_hkex(stock_code: str, keyword: str = None) -> list[dict]:
    """Search HKEX announcements"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www1.hkexnews.hk/search/titlesearch.xhtml")
        page.fill("input[name='stockId']", stock_code)
        if keyword:
            page.fill("input[name='title']", keyword)
        page.click("input[value='搜寻']")
        page.wait_for_selector(".result-table", timeout=15000)
        # Extract results...
        browser.close()
```

**ct_gov.py — ClinicalTrials.gov**

```python
# Official REST API, structured JSON, very friendly
# 官方 REST API，返回结构化 JSON，非常友好
import requests

BASE = "https://clinicaltrials.gov/api/v2"

def search_trials(sponsor: str, status: str = "RECRUITING,ACTIVE_NOT_RECRUITING"):
    """Search trials by sponsor"""
    params = {
        "query.spons": sponsor,
        "filter.overallStatus": status,
        "pageSize": 100,
        "format": "json"
    }
    resp = requests.get(f"{BASE}/studies", params=params)
    return resp.json()
```

#### 2. Parsers ★ Hardest / 整个项目最难

**pipeline.py — Pipeline Extraction / 管线自动提取**

This is the highest technical barrier. 10-K filings have no "standard pipeline table format" — every company writes differently. 这是技术含量最高的模块。10-K 中没有"统一格式的管线表"——每家公司写法不同。

**Strategy / 策略: LLM-Assisted Extraction**

```python
def extract_pipeline(html_10k: str, company_name: str) -> pd.DataFrame:
    """
    Extract pipeline assets from 10-K HTML
    从 10-K HTML 中提取管线资产表

    3-step workflow / 三步流程:
    1. BeautifulSoup locate blocks with pipeline/clinical keywords
       定位包含 pipeline/clinical 关键词的区块
    2. Try pandas.read_html() directly → if successful, normalize columns
       尝试 pandas.read_html() 直接解析表格→如果成功，标准化列名
    3. If messy format or inline paragraphs → feed to LLM, request structured JSON
       如果表格格式混乱或管线埋在正文段落里 → 喂给 LLM，要求输出结构化 JSON

    Returns:
        DataFrame columns: asset | target | modality | phase | indication |
                          next_milestone | expected_timeline | notes
    """
```

**deals.py — Deal Term Extraction / 交易条款自动提取**

8-K exhibits are often 50+ page PDF legal texts. LLM does one-shot extraction:

8-K 附件通常是几十页的 PDF 法律文本。用 LLM 做一次性提取：

```python
def extract_deal_terms(pdf_path: str) -> dict:
    """
    Auto-extract key terms from License Agreement PDF
    从 License Agreement PDF 中自动提取关键条款

    Extracted fields / 提取字段:
    {
        "parties": ["Merck", "Kelun-Biotech / 默沙东, 科伦博泰"],
        "deal_date": "2022-12-22",
        "asset": "SKB264 (TROP2 ADC)",
        "upfront": 47_000_000,              # $47M
        "total_deal_value": 1_400_000_000,  # $1.4B
        "milestones": {
            "development": [...],
            "regulatory": [...],
            "commercial": [...]
        },
        "royalty": "high-single to low-double digit %",
        "territory": "ex-China global",
        "exclusivity": "...",
        "termination": "..."
    }
    """
```

#### 3. Valuation Engine / 估值引擎

**rnpv.py — Risk-Adjusted Net Present Value / 风险调整净现值**

```python
class rNPV:
    """
    rNPV = Σ (each pipeline asset × PoS × NPV_of_FCF)

    Per asset / 对每个资产:
    1. Estimate peak sales (patient population × penetration × annual cost)
       估算峰值销售额（适应症人群 × 渗透率 × 年治疗费）
    2. DCF discount annual FCF over patent life
       对专利期内每年 FCF 做 DCF 折现
    3. × Success probability (lookup by clinical phase)
       × 成功概率（按临床阶段查表）

    Industry-standard PoS / 行业标准 PoS (BIO Industry Report):
    """
    POS_TABLE = {
        "Preclinical": 0.05,
        "Phase I": 0.07,
        "Phase II": 0.15,
        "Phase III": 0.50,
        "NDA/BLA": 0.85,
        "Approved": 1.00
    }

    def __init__(self, discount_rate=0.11, tax_rate=0.15): ...

    def add_asset(self, name, phase, peak_sales,
                  launch_year, peak_year, patent_expiry,
                  pos=None, cogs=0.15, sgna=0.25, rd=0.20): ...

    def calculate(self) -> pd.DataFrame: ...
```

**sensitivity.py — Sensitivity Analysis / 敏感性分析**

```python
def tornado_chart(valuation, parameters: list[str], range_pct=0.2):
    """Tornado chart: which assumptions drive valuation most?
       龙卷风图：哪些假设对估值影响最大？
       Parameters: Peak Sales, PoS, Discount Rate, COGS% ±20%
    """

def monte_carlo(valuation, n_simulations=10000):
    """Monte Carlo simulation / 蒙特卡洛模拟
       PoS → Beta distribution, Peak Sales → Log-normal distribution
       Output: Valuation probability distribution + 95% CI
       输出：估值概率分布图 + 95% 置信区间
    """
```

#### 4. CLI / 命令行入口

```python
# pharmover/cli.py
import typer

app = typer.Typer(name="pharmover", help="Biotech BD Intelligence Engine")

@app.command()
def analyze(ticker: str, methods: str = "rnpv", output: str = "report.pdf",
            llm: bool = False):
    """One-click analysis: Data → Parse → Valuate → Report
       一键分析：数据获取 → 解析 → 估值 → 报告"""
    ...

@app.command()
def pipeline(ticker: str, source: str = "sec"):
    """Extract pipeline only, skip valuation / 只提取管线，不跑估值"""
    ...

@app.command()
def compare(tickers: list[str]):
    """Cross-company pipeline comparison / 多公司管线横向对比"""
    ...
```

---

### Roadmap / 分阶段路线

| Phase / 阶段 | Timeline / 时间 | Focus / 重点 | Acceptance / 验收标准 |
|:---|:---|:---|:---|
| **0: Scaffold** | 2-3 days | Package structure, venv, CLI skeleton, pytest framework | `pharmover --help` runs |
| **1: Crawling** | 1 week | SEC EDGAR, HKEX, ClinicalTrials, RSS news | `pharmover fetch ONC --source sec` downloads BeiGene 10-Ks |
| **2: Parsing ★** | 2-3 weeks | LLM-assisted pipeline extraction, XBRL financials, deal PDFs | Input 10-K → Output structured pipeline DataFrame |
| **3: Valuation** | 1 week | rNPV core class, DCF, comps, precedents, Monte Carlo | Input pipeline CSV → Output rNPV results + tornado chart |
| **4: Reporting** | 1 week | Jinja2 templates, WeasyPrint PDF, Plotly dashboard | `pharmover analyze ONC` produces PDF + HTML dashboard |
| **5: Polish** | 1 week | Bilingual README, 3 example notebooks, GitHub release | Live on GitHub with topics: `biotech` `rnpv` `sec-edgar` `pharma-bd` |

---

### Why This Project Has Reach / 为什么这个项目有传播力

1. **Real Pain Point / 痛点真实**: China biotech BD professionals and investors do this manually every day
2. **High Barrier / 门槛够高**: Requires programming + SEC/HKEX data + biotech pipeline logic — you sit at this intersection
3. **Lightweight / 技术不复杂**: Core dependencies <10 Python packages, no GPU needed
4. **Install & Run / 即装即用**: `pip install pharmover` → one command to full analysis
5. **Unique Positioning / 定位独特**: Not commercial SaaS, not AI black box — open-source vertical analytics framework (QuantLib/Pharmpy playbook)

---

### Reference / 参考资源

- **SEC EDGAR**: https://efts.sec.gov/ | sec-edgar-downloader docs
- **ClinicalTrials.gov API v2**: https://clinicaltrials.gov/api/v2/
- **BIO Industry Report**: Clinical Development Success Rates (annual free report)
- **Damodaran (Valuation)**: https://pages.stern.nyu.edu/~adamodar/
- **OpenAI API**: https://platform.openai.com/docs/
- **LangChain**: https://python.langchain.com/

---

<a name="中文"></a>

---

## 中文

> **定位**：把药企 BD 团队每年花 $100K+ 找咨询公司做的那套交易分析和管线估值，变成一个透明、可复现、可定制的开源工具。
>
> **对标**：QuantLib（量化金融开源定价库）× BioCentury（BD 行业情报标准），走开源垂直分析框架路线，不走商业 SaaS 路线。

### B.Y. PharmOver 不是什么

| 我们不是 | 为什么 |
|:---|:---|
| **Bloomberg Terminal** | 没有新闻收集能力，不做实时行情 |
| **Cortellis / EvaluatePharma** | 没有 30 年数据积累，不卖封闭数据库 |
| **Ferma / Ambrosia (AI 新贵)** | 不做黑箱 AI 分析——所有计算可审计、可复现 |
| **LLM Wrapper** | AI 只是导航层，分析逻辑是你写的确定性代码 |

### B.Y. PharmOver 是什么

```
开源 BD 分析框架 = 自建知识库 + 确定性计算引擎 + AI 导航层
```

### 为什么不直接用 ChatGPT

ChatGPT 能聊 BD 概念，但它不知道百济最新 10-K 里泽布替尼的 Peak Sales 假设、算不出带敏感性分析的 rNPV、给不出先例交易条款对比表。B.Y. PharmOver 每一条结论背后都有可追溯的 SEC filing URL 和可审计的 Python 代码。

### 快速开始

```bash
pip install pharmover
pharmover analyze ONC          # BeiGene / 百济神州一键分析
pharmover rnpv --help           # rNPV subcommand
pharmover comps ADC Phase_II    # Comparable deals / 可比交易
pharmover financials ONC        # SEC financial snapshot / 拉财报
```

### 四层架构

| 层级 | 名称 | 技术栈 |
|:---|:---|:---|
| Layer 1 | 数据获取层 | SEC EDGAR / HKEX 披露易 / ClinicalTrials API |
| Layer 2 | 知识库层 ★ 核心 | 300+ 结构化交易 / PoS 矩阵 / 分成率基准 |
| Layer 3 | 计算引擎层 | rNPV / DCF / 可比交易 / 蒙特卡洛 (numpy/scipy) |
| Layer 4 | Agentic 导航层 | Claude/GPT Function Calling，不训模型 |

### 路线图

- **Phase 0（2-3天）**：脚手架，`pharmover --help` 可运行
- **Phase 1（1周）**：SEC/HKEX/ClinicalTrials 数据获取
- **Phase 2（2-3周）★**：LLM 辅助管线 + 财报 + 交易条款解析
- **Phase 3（1周）**：rNPV、DCF、可比交易、蒙特卡洛
- **Phase 4（1周）**：PDF 报告 + Plotly 交互看板
- **Phase 5（1周）**：双语 README、示例 Notebook、发布 GitHub

---

## Project Docs / 项目文档

| Document / 文档 | Content / 内容 |
|:---|:---|
| [[技术架构四层详解]] | Four-layer architecture: responsibilities, tool selection, code estimates |
| [[核心护城河与技能分工]] | Three irreplaceable files, capability matrix, build vs. buy decisions |

### Knowledge Base / 相关知识库

| Document / 文档 | Content / 内容 |
|:---|:---|
| [[../医药BD知识库/BD分析平台建设/BD分析平台建设概述\|BD分析平台建设概述]] | Product positioning theory |
| [[../医药BD知识库/BD分析平台建设/开源垂直分析框架对标\|开源垂直分析框架对标]] | QuantLib / Pharmpy / Monocle benchmarking |
| [[../医药BD知识库/BD财务建模/rNPV估值方法论深度解析\|rNPV估值方法论深度解析]] | rNPV methodology deep dive |
| [[../医药BD知识库/BD财务建模/蒙特卡洛模拟在BD估值中的应用\|蒙特卡洛模拟在BD估值中的应用]] | Monte Carlo in BD valuation |

---

## License / 许可证

MIT — Free for commercial and academic use / 免费商用和学术使用

---

*Report generated by B.Y. PharmOver v0.1 | 报告由 B.Y. PharmOver v0.1 自动生成*
*GitHub: https://github.com/bryantyugenius/B.Y.-PharmOver*
