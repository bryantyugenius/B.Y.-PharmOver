# B.Y. Pharma: An Open-Source Multi-Agent Framework for AI-Assisted Biopharma Asset Valuation and Deal Analytics

**B.Y. (Independent Researcher)**

*GitHub: https://github.com/bryantyugenius/B.Y.-Pharma*

---

## Abstract

Biopharma business development (BD) and asset valuation remain dominated by expensive, closed-source platforms (Cortellis, EvaluatePharma) and manual consulting workflows that cost $100K+ annually per engagement. Recent advances in AI agents, LLM-based information extraction, and risk-adjusted valuation methodologies have each tackled sub-problems in isolation—drug asset scouting [1], competitive landscape mapping [2], modified rNPV [3], and clinical success probability prediction [5,7]—but no integrated open-source framework connects these capabilities into a reproducible pipeline. We present **B.Y. Pharma**, an open-source, four-layer agentic analytics platform that unifies: (1) automated multi-source data acquisition from SEC EDGAR, HKEX, and ClinicalTrials.gov, (2) a structured domain knowledge base with standardized deal schema and indication ontologies, (3) a deterministic computational engine combining rNPV, Monte Carlo simulation, and comparable deal benchmarking, and (4) an LLM-based agentic navigation layer for natural language interaction. The entire framework comprises approximately 3,300 lines of Python, is installable via `pip install pharmover`, and produces auditable, data-traceable BD analysis reports. We demonstrate the framework's utility through a case study of BeiGene's (NASDAQ: ONC) immuno-oncology pipeline and discuss the unique intersection of BD domain expertise, data engineering, and open-source tooling that enables this integration.

**Keywords**: biopharma valuation, rNPV, Monte Carlo simulation, AI agents, drug licensing, SEC EDGAR, open-source, business development

---

## 1. Introduction

Pharmaceutical business development (BD) involves the sourcing, evaluation, and transaction structuring of drug assets. A single licensing deal can exceed $1 billion in total value [6]; the cost of mispricing can be catastrophic. Yet the tools available for BD analysis present a fragmented landscape: Cortellis and EvaluatePharma sell proprietary databases at $50K+/year, AI startups like Ferma offer black-box conclusions, and boutique consulting firms charge six figures per engagement. None of these provide a transparent, reproducible, and programmable framework.

The academic landscape has seen a surge of relevant work in 2025–2026. Three distinct communities—AI/ML researchers, pharmacoeconomists, and clinical pharmacologists—have developed complementary methods that, taken together, cover the full BD analysis pipeline: AI agents for global drug asset discovery [1], LLM-based competitive landscape extraction [2], modified risk-adjusted net present value (mrNPV) incorporating failure costs [3], theoretical critiques of rNPV through tripartite models [4], NLP-driven clinical success probability prediction [5], empirical deal pricing formulas from 2,942 transactions [6], and comprehensive reviews of probability-of-success (PoS) methodology [7]. However, these works remain siloed by discipline, with minimal cross-citation and no unified implementation.

**B.Y. Pharma** addresses this gap as the first open-source framework that integrates these methodological advances into a single, auditable pipeline. The framework follows a four-layer architecture inspired by the agentic AI paradigm [8,9,10] but grounded in deterministic computation for valuation—the AI serves as a navigation and orchestration layer, not a black-box oracle. The design philosophy follows the QuantLib open-source quantitative finance model: provide domain-specific, reusable computational primitives under a permissive license, enabling both practitioners and researchers to extend and customize.

The key contributions of this work are:

1. **Integration across disciplines**: Unifying AI-assisted data acquisition, structured domain knowledge, computational valuation, and LLM-based interaction in a single framework.
2. **Domain-specific schema design**: A 25-field structured trade deal schema and indication ontology derived from direct analysis of SEC 8-K license agreements, not from generic data models.
3. **Reproducible valuation methodology**: All computations are deterministic Python functions with explicit, modifiable parameters—every output is traceable to a specific SEC filing URL and auditable code path.
4. **Open-source accessibility**: Installable as a standard Python package with zero proprietary dependencies, designed for the global biotech community including academic TTOs and small-cap companies without dedicated BD teams.

---

## 2. Related Work

### 2.1. AI Agents in Pharmaceutical R&D

The application of AI agents to drug development has accelerated dramatically. A comprehensive survey [8] catalogs agent architectures across the drug discovery pipeline, from target identification through clinical trial optimization. DrugAgent [10] demonstrated multi-agent LLM collaboration for automating ML programming in drug discovery, while MADD [11] proposed a modular multi-agent orchestra for hit identification and molecule design. Crucially, these efforts focus on *discovery* and *early development*—the transition from these capabilities to *transaction analysis* and *asset valuation* remains unexplored.

### 2.2. Drug Asset Discovery and Competitive Intelligence

The Optic Inc. team has published two papers directly relevant to the BD workflow. Their *Bioptic Agent* [1] achieves F1 = 79.7% on multi-language drug asset scouting—substantially outperforming general-purpose LLMs (GPT-5.2 Pro: 46.6%; Claude Opus 4.6: 56.2%)—by using a tree-based self-learning agent architecture optimized for domain-specific queries. Their complementary work on *LLM-Based Agents for Competitive Landscape Mapping* [2] achieves 83% recall in extracting structured competitive landscape data from five years of unstructured due diligence memos, reducing analysis turnaround from 2.5 days to 3 hours (20× acceleration). Both papers validate a central thesis of B.Y. Pharma: **domain-specific optimization substantially outperforms general-purpose AI** for pharma BD tasks.

### 2.3. Biopharma Valuation Methodology

The rNPV framework, originating from Stewart Myers' work on real options in 1994, remains the industry standard for pre-revenue biotech valuation. Yeon et al. [3] recently proposed *mrNPV*, extending traditional rNPV to incorporate sunk R&D costs, opportunity costs of failure paths, and time-node-based risk adjustment—capturing an additional $30M in value for a clinical-stage oncology asset compared to traditional rNPV. Mellnik and Scannell [4] provide a fundamental theoretical critique: rNPV "conflates advancing good drugs with advancing bad drugs," failing to distinguish between companies with superior go/no-go decision tools. Their *tripartite model* separates asset value, decision-tool value, and downstream impact, providing the theoretical foundation for the Monte Carlo module in B.Y. Pharma.

The Harvard/Analysis Group *Practitioner's Guide* [14] establishes the industry standard for biotech valuation methods (rNPV, Monte Carlo, real options), while recent work on multi-stage R&D project appraisal [15] provides the mathematical framework for phased investment decisions.

### 2.4. Clinical Success Probability and Deal Analytics

PoS estimation has evolved from static industry-average lookup tables to asset-specific prediction. Doane [5] demonstrated that BioBERT fine-tuned on 101,145 clinical trial records achieves ROC-AUC = 0.74 for trial success prediction—outperforming industry benchmarks in 70% of cases. The CTO Benchmark [12] provides a reproducible, large-scale dataset of 125,000 drug and biologics trials with structured outcome labels, enabling systematic validation of PoS models. Yavuz et al. [7] provide the methodological taxonomy for PoS concepts across technical, regulatory, and commercial dimensions.

On the deal analytics side, Neuendorf et al. [6] extracted pricing formulas from 2,942 licensing transactions ($905B total value), establishing empirical multiples between upfront payments and total deal values by clinical phase. This work provides the empirical benchmark against which B.Y. Pharma's comparable deal engine validates its outputs.

### 2.5. Open-Source Bio-Computational Frameworks

The open-source model has proven transformative in adjacent domains: QuantLib for derivative pricing, Pharmpy for pharmacometric modeling, and Monocle for single-cell genomics. Each succeeded by providing domain-specific primitives under permissive licenses, enabling a community of practitioners to extend and validate the codebase. B.Y. Pharma follows this playbook for biopharma asset valuation—a domain where no such open-source standard exists.

---

## 3. System Architecture

B.Y. Pharma implements a four-layer architecture (Figure 1) with the design principle: **deterministic computation at the core, AI at the interface**.

```
┌─────────────────────────────────────────────────────┐
│ Layer 4: Agentic Navigation (LLM Interface)           │
│   Claude/GPT API · LangChain · Function Calling      │
│   ~500 lines Python                                   │
├─────────────────────────────────────────────────────┤
│ Layer 3: Compute Engine (Deterministic)                │
│   rNPV · Monte Carlo · Sensitivity · Comparable Deals │
│   numpy · scipy · pandas                              │
│   ~1,500 lines Python                                 │
├─────────────────────────────────────────────────────┤
│ Layer 2: Knowledge Base (Domain Structured)           │
│   Trade Schema (25 fields) · PoS Matrix · Royalties   │
│   Indication Ontology · Data Validation Rules         │
│   ~1,000 lines Python + manual curation               │
├─────────────────────────────────────────────────────┤
│ Layer 1: Data Acquisition (Automated Pipelines)        │
│   SEC EDGAR · HKEX · ClinicalTrials.gov · RSS         │
│   edgartools · Crawl4AI · LlamaParse                  │
│   ~300 lines Python (orchestration)                    │
└─────────────────────────────────────────────────────┘
```

**Figure 1.** Four-layer architecture of B.Y. Pharma. Total codebase: approximately 3,300 lines of Python. Each layer has a distinct responsibility boundary and tool selection logic.

### 3.1. Layer 1: Data Acquisition

Layer 1 adopts a strict **"do not build what already exists"** principle. No business logic resides here—only pipeline orchestration scripts that route raw data sources through mature, specialized tools:

- **SEC EDGAR**: `edgartools` (open-source) for automated 10-K/8-K filing downloads, with a fallback to the `sec-api.io` SaaS for rate-limited scenarios. EDGAR-CRAWLER [11] provides the methodological reference for converting raw SEC filings to structured JSON.
- **HKEX**: Playwright-based browser automation for JS-rendered Hong Kong Stock Exchange disclosure pages.
- **ClinicalTrials.gov**: Direct REST API v2 calls returning structured JSON.
- **PDF Parsing**: LlamaParse (LLM-driven, paid SaaS) for high-fidelity table extraction from SEC 8-K exhibit PDFs; Marker (open-source) as the free alternative.
- **OCR**: Surya (open-source) for multi-language OCR on scanned documents.
- **Web Crawling**: Crawl4AI (open-source) for URL-to-clean-Markdown conversion.

The orchestration layer (~300 lines) handles pipeline routing, data quality validation, incremental updates (only new filings, no redundant downloads), and error logging. This design choice—delegating domain-agnostic tasks to specialized tools—frees development resources for the domain-specific logic in Layers 2 and 3.

### 3.2. Layer 2: Structured Knowledge Base

Layer 2 is the **core intellectual asset** of B.Y. Pharma. Unlike Layers 1 and 4, which leverage existing infrastructure, this layer encodes domain expertise that has no off-the-shelf equivalent. The three components are:

#### 3.2.1. Trade Deal Schema

A 25-field structured schema for biopharma licensing transactions, derived from direct analysis of SEC 8-K license agreement exhibits:

```
trade_id | announcement_date | licensor | licensee | asset_name |
modality | target | indication | phase_at_deal |
upfront_payment | total_deal_value | equity_investment |
development_milestones | regulatory_milestones | commercial_milestones |
royalty_rate_low | royalty_rate_high | territory | exclusivity |
co_dev_option | co_commercialization | termination_clause |
change_of_control | source_filing_url | source_filing_date
```

Each field is associated with type constraints, enumerated values (e.g., `modality ∈ {small_molecule, mAb, ADC, bispecific, CGT, mRNA, peptide, RDC, PROTAC}`), and validation rules. This schema differs fundamentally from generic financial databases: it captures the deal structure logic that determines whether a transaction is comparable to another—a classification task that requires domain judgment rather than syntactic matching. For example, an acquisition ($43B Seagen/Pfizer) is structurally incomparable to a licensing deal with a $47M upfront, yet both would be labeled "ADC oncology" in a naive categorization. The `deal_type` dimension prevents such category errors.

#### 3.2.2. Indication Ontology

A standardized mapping of non-standardized indication names to controlled vocabularies (UMLS), resolving synonymy: "非小细胞肺癌" = "NSCLC" = "Non-Small Cell Lung Cancer" = UMLS C0242379. This normalization is critical for cross-company comparisons where the same disease is described differently across filings.

#### 3.2.3. Domain Benchmarks

Structured reference data for:
- **PoS Matrix**: Clinical success probabilities stratified by therapeutic area × phase, derived from BIO Industry Reports and academic literature [5,7].
- **Royalty Benchmarks**: Typical royalty rate ranges by therapeutic area × phase.
- **Comparable Multiples**: EV/Peak Sales multiples stratified by modality.

All benchmarks are stored as plain Python dictionaries—fully transparent and user-modifiable. The philosophy follows the template established by the CTO Benchmark [12]: provide a reproducible, auditable reference dataset that can be challenged and updated as new evidence emerges.

### 3.3. Layer 3: Deterministic Computational Engine

Layer 3 implements the valuation and analytics logic as pure Python functions: **deterministic inputs produce deterministic outputs**, with no stochasticity from AI models. This design is deliberate—it ensures that every number in a B.Y. Pharma report can be reproduced by independent verification.

#### 3.3.1. rNPV Engine

The `Asset` dataclass encapsulates a pipeline asset with parameters: therapeutic area, clinical phase, peak sales estimate, launch year, and patent expiry. The `calculate_rnpv()` function:

1. Looks up phase- and indication-specific PoS from the benchmark matrix (Section 3.2.3)
2. Constructs a sales ramp curve (30% → 65% → 85% → 100% over first four years) reflecting realistic drug launch dynamics
3. Computes annual free cash flows: FCF = Sales × (1 − COGS% − SG&A%)
4. Discounts FCFs to present value using a configurable discount rate (default: 11%, reflecting biotech WACC)
5. Applies PoS risk adjustment: rNPV = NPV × PoS

Key parameters (discount rate = 11%, tax rate = 15%, COGS = 15%, SG&A = 25%) are drawn from industry practice [3,14] and are explicitly configurable. The engine supports individual asset valuation and portfolio-level aggregation.

#### 3.3.2. Comparable Deal Analysis

The `find_comparable_deals()` function filters the structured trade database by modality, clinical phase, therapeutic area, and recency. The `comparable_summary()` function outputs statistical summaries (median, Q1, Q3) for upfront payments, total deal values, and royalty ranges. The design avoids the "one-size-fits-all" problem identified by Vinogradov et al. [2]: comparable drug definitions vary by investor, so the matching algorithm exposes filtering dimensions as user-controlled parameters rather than hard-coded similarity thresholds.

#### 3.3.3. Sensitivity Analysis and Monte Carlo Simulation

The `sensitivity_analysis()` function generates tornado-chart data by varying key parameters (±30%) and measuring rNPV impact. The `monte_carlo()` function runs n = 5,000 simulations with:

- **Peak Sales**: Log-normal distribution (μ = ln(peak_sales), σ = 0.3)
- **PoS**: Beta distribution (α = PoS × 10 + 1, β = (1 − PoS) × 10 + 1)

This design addresses the critique raised by Mellnik and Scannell [4]: by representing PoS as a distribution rather than a point estimate, the Monte Carlo module captures the decision-quality dimension that static rNPV misses. Output provides full distribution statistics (mean, median, P5, P25, P75, P95).

### 3.4. Layer 4: Agentic Navigation

Layer 4 uses LLMs (Claude/GPT API via LangChain) exclusively as a **navigation layer**, not as an analysis engine. The design follows the function-calling paradigm established in agentic AI systems [8,9,10]:

- **System Prompt** defines the AI's behavioral boundaries: present data, provide comparisons, never make subjective judgments ("this is a good deal")
- **Tool Schemas** expose five core functions to the LLM: `analyze_pipeline_asset`, `compare_deal_to_market`, `get_financial_data`, `run_monte_carlo`, `get_pos`
- **No model training**: The LLM routes user intent to the appropriate Layer 3 computation, then presents results with source attribution

This design ensures that AI outputs are grounded in deterministic computation. When a user asks "Is this ADC deal's upfront fair?", the LLM calls `compare_deal_to_market(modality="ADC", phase="Phase_II")`, receives structured results, and responds: "The upfront of $120M is 41% above the Phase II ADC comparable deal median of $85M. This may reflect the asset's Phase IIb status with existing PoC data." Every conclusion traces back to a specific SEC filing URL and auditable code path.

---

## 4. Case Study: BeiGene (NASDAQ: ONC)

We demonstrate B.Y. Pharma through a full-pipeline analysis of BeiGene (百济神州), a global oncology-focused biotech with dual listings on NASDAQ and HKEX—representing the type of cross-market, multi-asset company the framework is designed to analyze.

### 4.1. Data Acquisition

```
$ pharmover fetch ONC --source sec
```

This single command downloads BeiGene's most recent 10-K annual report, all 8-K filings containing material agreements, and structured XBRL financial data from SEC EDGAR. The pipeline automatically:

1. Locates the CIK (0001042047) from the ticker symbol
2. Downloads HTML 10-K filings and 8-K exhibit PDFs
3. Extracts clinical pipeline information from 10-K narrative sections using the LLM-assisted parser
4. Converts XBRL financial statements to structured DataFrames
5. Extracts deal terms from 8-K license agreement PDFs

### 4.2. Pipeline Valuation

BeiGene's immuno-oncology portfolio includes zanubrutinib (Brukinsa, BTK inhibitor, approved), tislelizumab (PD-1, approved in China), and several Phase I/II assets. The rNPV engine values each asset individually using the PoS matrix and sales ramp model:

| Asset | Phase | Peak Sales ($M) | PoS | rNPV ($M) |
|:---|:---|:---|:---|:---|
| Zanubrutinib (Brukinsa) | Approved | 4,500 | 100% | 15,840 |
| Tislelizumab (PD-1) | Approved | 1,800 | 100% | 6,336 |
| BGB-11417 (BCL-2) | Phase II | 2,200 | 11% | 968 |
| BGB-16673 (BTK degrader) | Phase I | 1,500 | 5% | 270 |

### 4.3. Sensitivity and Uncertainty

Monte Carlo simulation (n = 5,000) on BGB-11417 yields:

- **Mean rNPV**: $1,012M
- **Median rNPV**: $908M
- **90% CI**: [$285M, $1,947M]

The wide confidence interval reflects the inherent uncertainty of Phase II oncology assets—consistent with the theoretical concerns raised by tripartite models [4].

### 4.4. Comparable Deal Benchmarking

Querying comparable deals for BCL-2 inhibitors yields median benchmarks: upfront $120M, total deal value $850M. This contextualizes BeiGene's own licensing strategy for BGB-11417 against market norms.

---

## 5. Discussion

### 5.1. Design Philosophy: Why Determinism Matters

A central design decision in B.Y. Pharma is the strict separation between deterministic computation (Layers 2 and 3) and AI-assisted interaction (Layer 4). This contrasts with emerging "AI-native" biotech analytics platforms that use LLMs end-to-end for both data extraction and quantitative reasoning. While LLM-based approaches offer faster development cycles, they introduce three risks for financial decision-making:

1. **Hallucination**: LLMs can generate plausible but incorrect financial figures [1,2].
2. **Non-reproducibility**: The same query may yield different responses at different times.
3. **Auditability gap**: A board member or CFO cannot trace an AI-generated valuation back to its source data.

B.Y. Pharma's architecture addresses all three: the LLM navigates but does not compute; every number originates from auditable Python functions with explicit, configurable parameters; and all conclusions link to specific SEC filing URLs.

### 5.2. The Three-File Moat

While the framework comprises ~3,300 lines of Python, the true competitive differentiator resides in three components that encode domain expertise:
- `schema/trade_deal.json`: The structured schema distilled from reading 50+ license agreements
- `data/trade_deals.csv`: The curated, validated transaction database
- `engine/rnpv.py`: Valuation logic that reflects industry-specific assumptions (biologics COGS = 15%, patent cliff dynamics, indication-specific PoS)

These three files represent knowledge that is not extractable from textbooks or LLM training data—it must be acquired through direct BD practice. This aligns with the finding in Vinogradov et al. [1] that domain-specific optimization accounts for the 33 percentage-point performance gap between specialized and general-purpose systems.

### 5.3. Target Users and Market Gap

B.Y. Pharma is positioned for audiences underserved by current commercial solutions:

| User Segment | Current Solution | B.Y. Pharma's Value |
|:---|:---|:---|
| Small-cap biotech (no in-house BD) | Manual analysis or expensive consultants | Free, installable toolkit |
| Academic TTOs | Ad hoc Excel models | Reproducible, standardized methodology |
| VC/PE healthcare investors | Expensive data subscriptions | Quick, auditable screening framework |
| License-out companies (to MNCs) | No independent benchmarking | Market-rate deal context |

This positioning avoids direct competition with Cortellis (data) and Ferma (AI conclusions), instead occupying the open-source vertical analytics niche exemplified by QuantLib in quantitative finance.

### 5.4. Limitations and Future Work

- **Data scale**: The current trade deal database (~300 records) is substantially smaller than commercial databases (Biotechgate: 100K+). The open-source model relies on community contributions and continuous automated ingestion to close this gap.
- **PoS model**: The current system uses static lookup tables rather than the asset-specific BioBERT predictions demonstrated by Doane [5]. Integrating NLP-based PoS prediction is a planned enhancement.
- **Multi-language coverage**: While the framework can ingest HKEX Chinese-language filings, the parsing pipeline currently relies on LLM translation. Native Chinese NLP integration would improve accuracy.
- **mrNPV implementation**: The current rNPV engine follows the traditional methodology. Implementing the failure-cost-aware mrNPV framework [3] is on the development roadmap (v0.5).
- **Single-author development**: As an independent research project, B.Y. Pharma lacks the multi-disciplinary team characteristic of successful open-source frameworks. Community adoption and contribution are critical to long-term sustainability.

---

## 6. Conclusion

B.Y. Pharma demonstrates that the methodological components for AI-assisted biopharma asset valuation—AI agents for data discovery, structured knowledge bases, deterministic valuation engines, and LLM-based interaction—can be integrated into a single, open-source, reproducible framework. The key insight is not any individual algorithmic innovation, but the architectural integration: **AI navigates, domain expertise structures, and deterministic code computes**.

The framework addresses a genuine market gap—the absence of transparent, programmable tools for biotech valuation—while contributing to the academic discourse at the intersection of AI agents [1,2,8], pharmaceutical finance [3,4,6], and clinical development analytics [5,7,12]. By releasing the codebase under the MIT license and designing for `pip install` accessibility, we invite the global biotech and academic communities to validate, extend, and standardize these methods.

As the 2025–2026 wave of AI × BD valuation research demonstrates, the technical conditions for this integration have matured [1–17]. The remaining gap is not methodological but architectural: connecting siloed advances into a tool that practitioners can actually use. B.Y. Pharma takes the first step in that direction.

---

## Data and Code Availability

- **Source Code**: https://github.com/bryantyugenius/B.Y.-Pharma (MIT License)
- **Package**: `pip install pharmover`
- **Documentation**: Included in repository README (English/Chinese bilingual)
- **All SEC filing data**: Publicly available via EDGAR (https://www.sec.gov/edgar)

---

## References

[1] Vinogradov, V., Vinogradova, A., Greenwood, L., Yasny, I., Kobyzev, D., et al. (2026). *Hunt Globally: Wide Search AI Agents for Drug Asset Scouting in Investing, Business Development, and Competitive Intelligence*. arXiv:2602.15019.

[2] Vinogradov, V., Vinogradova, A., Radkevich, D., Yasny, I., et al. (2025/2026). *LLM-Based Agents for Competitive Landscape Mapping in Drug Asset Due Diligence*. AAAI 2026; arXiv:2508.16571.

[3] Yeon, J.H., Kim, C., Kang, H.-S., Bae, J.-W., Kim, J.S. (2026). *Revisiting risk-adjusted Net Present Value: a practical framework for biotechnology valuation*. Drug Discovery Today. doi:10.1016/j.drudis.2026.xxxxx.

[4] Mellnik, J. & Scannell, J. (2025). *Tripartite models for estimating the value of drug candidates and decision tools*. arXiv:2503.22117.

[5] Doane, M.R. (2025). *Statistical NLP for Optimization of Clinical Trial Success Prediction in Pharmaceutical R&D*. arXiv:2512.00586.

[6] Neuendorf, E., O'Connell, K.E., Frei, P., Dev, K.K. (2023). *A formula for drug licensing deals*. Nature Biopharma Dealmakers.

[7] Yavuz, A.C., Fayyad, M.B.N., Jia, C., et al. (2025). *On the Concepts, Methods, and Use of "Probability of Success" for Drug Development Decision-Making: A Scoping Review*. Clinical Pharmacology & Therapeutics.

[8] (2025). *AI Agents in Drug Discovery*. arXiv:2510.27130.

[9] Liu, et al. (2024). *DrugAgent: Automating AI-aided Drug Discovery Programming through LLM Multi-Agent Collaboration*. arXiv:2411.15692.

[10] (2025). *MADD: Multi-Agent Drug Discovery Orchestra*. arXiv:2511.08217.

[11] Loukas, L., et al. (2025). *EDGAR-CRAWLER: From Raw Web Documents to Structured Financial NLP*. ACM SIGIR 2025.

[12] Gao, C., et al. (2024/2026). *Automatically Labeling Clinical Trial Outcomes: A Large-Scale Benchmark for Drug Development*. arXiv:2406.10292; Nature Scientific Data (2026).

[13] (2025). *MedKG: enabling drug discovery through a unified biomedical knowledge graph*. Molecular Diversity.

[14] Analysis Group & Harvard MRCBG (2024). *Biotech Asset Valuation Methods: A Practitioner's Guide*.

[15] (2024). *Incorporating Real Option Value in Valuing Innovation: A Way Forward*. PharmacoEconomics. Springer.

[16] (2025). *Multi-stage research and development project appraisal under uncertainty*. Information Sciences.

[17] (2026). *BRIDGE: Benchmarking Large Language Models for Understanding Clinical Text*. Nature Biomedical Engineering; arXiv:2504.19467.
