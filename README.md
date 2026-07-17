<div align="center">

# B.Y. Pharma

### Open-Source Biopharma BD Agentic Analytics Platform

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
  <b>English</b> | <a href="./README.zh.md">简体中文</a>
</p>

</div>

---

> **Positioning**: Transform the $100K+/yr consulting workflow that biopharma BD teams rely on — deal analysis & pipeline valuation — into a transparent, reproducible, open-source toolkit.
>
> **Benchmark**: QuantLib (open-source quantitative pricing library) × BioCentury (BD intelligence standard). Vertical open-source analytics framework — not commercial SaaS.

---

## What is B.Y. Pharma?

B.Y. Pharma is a four-layer open-source platform for AI-assisted biopharma asset valuation and deal analytics. It connects public data acquisition, structured domain knowledge, deterministic valuation computation, and LLM-based navigation into a single, auditable pipeline.

```
┌──────────────────────────────────────┐
│  Layer 4: Agentic Navigation (AI)    │  ← Claude/GPT via Function Calling
│  · Route user intent to tools        │     AI never computes; it presents
│  · Explain sources, never judge      │     traceable results
├──────────────────────────────────────┤
│  Layer 3: Compute Engine             │  ← numpy / scipy / pandas
│  · rNPV · DCF · Comps · Precedents  │     Every output is deterministic
│  · Sensitivity · Monte Carlo         │     and reproducible
├──────────────────────────────────────┤
│  Layer 2: Structured Knowledge Base  │  ← Self-built domain schemas
│  · 300+ structured deal records      │     25-field deal schema
│  · PoS matrix · Royalty benchmarks   │     UMLS indication ontology
│  · Comparable multiples              │
├──────────────────────────────────────┤
│  Layer 1: Data Acquisition           │  ← SEC EDGAR / HKEX / ClinicalTrials
│  · Automated filings ingestion       │     Public data, source-attributed
│  · PDF parsing · XBRL extraction     │
└──────────────────────────────────────┘
```

**Every conclusion traces back to a specific SEC filing URL and auditable Python code.**

---

## What B.Y. Pharma is NOT

| We are NOT | Why |
|:---|:---|
| **Bloomberg Terminal** | No real-time market data or news aggregation |
| **Cortellis / EvaluatePharma** | No 30-year proprietary database; we do not sell closed data |
| **Ferma / Ambrosia (AI startups)** | No black-box analysis — every calculation is auditable |
| **LLM Wrapper** | AI is only the navigation layer; the code is the deterministic engine |

---

## Quick Start

### Install

```bash
pip install pharmover
```

### Run a full analysis

```bash
# Analyze BeiGene pipeline (NASDAQ: ONC)
pharmover analyze ONC

# Run rNPV on a single asset
pharmover rnpv --asset BGB-11417 --phase Phase_II --peak-sales 2200

# Compare comparable deals for ADC Phase II
pharmover comps --modality ADC --phase Phase_II
```

### Use in Python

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

## Features

- **End-to-End Automation**: Public data → structured report, zero manual steps
- **Transparent Methodology**: Every computation is auditable Python code, not "AI says so"
- **Multi-Source Data**: SEC EDGAR, HKEX disclosures, ClinicalTrials.gov
- **Knowledge-Driven**: Self-built 300+ structured deal records and domain benchmarks
- **Customizable**: Modify parameters, swap data sources, or extend with your own assets
- **Portable**: `pip install` and run; designed for China biotech and global academic users

---

## Architecture

```
B.Y. Pharma/
│
├── pharmover/                    # Core package
│   ├── crawlers/                 # SEC, HKEX, ClinicalTrials
│   ├── parsers/                  # LLM-assisted extraction
│   ├── knowledge/                # Schema, benchmarks, ontology
│   ├── valuation/                # rNPV, DCF, comps, Monte Carlo
│   ├── agent/                    # LangChain function calling
│   └── cli.py                    # Typer CLI
│
├── data/                         # Local cache (gitignored)
├── examples/                     # Jupyter notebooks
├── tests/                        # pytest suite
├── paper/                        # JOSS paper and bibliography
├── pyproject.toml
├── LICENSE                       # MIT
└── README.md
```

---

## Target Users

| User Segment | Current Pain | B.Y. Pharma Value |
|:---|:---|:---|
| Small-cap biotech | No in-house BD team; expensive consultants | Free, installable valuation toolkit |
| Academic TTOs | Ad hoc Excel models | Reproducible, standardized methodology |
| Healthcare investors | $50K+/yr proprietary subscriptions | Quick, auditable screening framework |
| License-out companies | No independent benchmarking | Market-rate deal context |

---

## Roadmap

| Phase | Timeline | Focus | Deliverable |
|:---|:---|:---|:---|
| 0. Scaffold | Done | Package structure, CLI, tests | `pharmover --help` runs |
| 1. Crawling | Done | SEC, HKEX, ClinicalTrials | `pharmover fetch ONC --source sec` works |
| 2. Parsing | Ongoing | LLM-assisted pipeline & deal extraction | 10-K → structured pipeline DataFrame |
| 3. Valuation | Done | rNPV, DCF, comps, Monte Carlo | Pipeline CSV → rNPV + tornado chart |
| 4. Reporting | Done | PDF + HTML dashboard | `pharmover analyze ONC` produces reports |
| 5. Benchmarking | Next | Expand to Top 100 biopharma companies | Cross-company comps and longitudinal tracking |
| 6. Community | Next | JOSS submission, external contributors | Published paper + stable release |

---

## Contributing

We welcome issues, feature requests, and pull requests. See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

---

## License

[MIT License](./LICENSE) — free for commercial and academic use.

---

## Citation

If you use B.Y. Pharma in your research, please cite:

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

*Built for transparent biotech valuation. Powered by open data and deterministic computation.*

</div>
