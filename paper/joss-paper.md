---
title: "B.Y. Pharma: An Open-Source Multi-Agent Framework for Biopharma Asset Valuation and Deal Analytics"
tags:
  - Python
  - biopharma
  - business development
  - valuation
  - rNPV
  - AI agents
  - SEC EDGAR
  - open source
authors:
  - name: B.Y.
    affiliation: 1
affiliations:
  - index: 1
    name: Independent Researcher
date: 17 July 2026
bibliography: paper.bib
---

# Summary

Biopharma business development (BD) and asset valuation rely on closed-source platforms (e.g., Cortellis, EvaluatePharma) and high-cost consulting workflows that are neither transparent nor reproducible. **B.Y. Pharma** is an open-source Python framework that unifies four capabilities in a single, auditable pipeline: (1) automated acquisition of public data from SEC EDGAR, HKEX, and ClinicalTrials.gov; (2) a structured domain knowledge base with a 25-field deal schema and indication ontology; (3) a deterministic valuation engine implementing risk-adjusted net present value (rNPV), Monte Carlo simulation, and comparable deal benchmarking; and (4) an LLM-based agentic navigation layer that routes natural-language queries to deterministic functions. The framework is installable via `pip install pharmover` and released under the MIT license. It is designed for academic technology transfer offices, small-cap biotech companies, and healthcare investors who need transparent, programmable BD analytics without proprietary dependencies.

# Statement of Need

A single biopharma licensing transaction can exceed $1 billion in total value, yet the analytical tools available to evaluate such deals remain fragmented. Practitioners face three problems:

1. **Opacity**: Commercial databases (Cortellis, EvaluatePharma, DealForma) and AI-native platforms (Ferma, Ambrosia) provide conclusions without exposing underlying assumptions or calculations.
2. **Cost**: Boutique consulting engagements and enterprise subscriptions cost $50K–$100K+ per year, putting rigorous analysis out of reach for small-cap biotech and academic teams.
3. **Reproducibility gap**: Existing methods in the academic literature—rNPV, Monte Carlo, probability of success (PoS) models, and comparable deal analysis—are described as formulas but rarely implemented as open, reusable software that connects to live public data sources.

B.Y. Pharma addresses this gap by providing a transparent, open-source vertical analytics framework that follows the model of QuantLib in quantitative finance: domain-specific, auditable primitives under a permissive license, with the AI layer restricted to navigation and orchestration rather than quantitative reasoning.

# State of the Field

Several classes of tools address parts of the BD workflow:

- **Proprietary databases** (Cortellis, EvaluatePharma, Biotechgate) offer large transaction histories and pipeline data, but access is expensive, their schemas are opaque, and their outputs cannot be audited or extended programmatically.
- **AI-native BD startups** (Ferma, Ambrosia) automate competitive intelligence and deal screening, but they operate as black boxes: users cannot trace a valuation back to a specific SEC filing or reproduce a calculation.
- **Academic methods** have advanced rNPV [@yeon2026], PoS prediction [@doane2025], and clinical-trial benchmarking [@gao2024], but these contributions are typically published as papers or notebooks rather than as integrated, maintainable software packages.
- **General-purpose financial libraries** (QuantLib, Pyfolio) provide quantitative primitives but lack biopharma-specific constructs: PoS matrices, indication ontologies, milestone-structured licensing deals, and patent-cliff cash-flow dynamics.

None of these alternatives provides an integrated, open-source, and auditable pipeline from public data acquisition to BD-grade valuation. B.Y. Pharma fills this niche.

# Software Design

B.Y. Pharma follows a four-layer architecture with the design principle: **deterministic computation at the core, AI at the interface**.

- **Layer 1: Data acquisition**. Automated pipelines fetch filings from SEC EDGAR using `edgartools`, HKEX disclosures via Playwright, and ClinicalTrials.gov records via the official REST API. PDFs are parsed with LlamaParse or Marker; unstructured web content is converted to Markdown using Crawl4AI. This layer contains no business logic—only routing, incremental updates, and source attribution.
- **Layer 2: Structured knowledge base**. A 25-field deal schema derived from SEC 8-K license agreements, a UMLS-based indication ontology, and benchmark dictionaries (PoS by phase/therapeutic area, royalty ranges, EV/peak-sales multiples). These are stored as transparent Python objects and CSV files rather than opaque database tables.
- **Layer 3: Deterministic computation**. Pure Python functions implement rNPV, DCF, comparable deal summaries, sensitivity analysis, and Monte Carlo simulation. All parameters are explicit and configurable; all outputs are reproducible from the same inputs.
- **Layer 4: Agentic navigation**. Claude or GPT APIs, accessed via LangChain function calling, interpret user intent and dispatch the appropriate Layer 3 tool. The LLM never computes; it presents traceable results with citations to source filings and code paths.

This separation mitigates the three risks of end-to-end LLM systems in financial decision-making: hallucination, non-reproducibility, and the inability to audit outputs.

# Research Impact Statement

B.Y. Pharma is currently at prototype stage (v0.1). The codebase is released as open-source software under the MIT license and is installable via PyPI. It is intended to serve three communities: academic technology transfer offices that need reproducible valuation for spin-out assets; small-cap biotech companies without dedicated BD teams; and healthcare investors seeking a transparent, auditable screening framework. Adoption evidence, external contributions, and publications using the software will be tracked as the project matures beyond its initial 6-month public development window.

# AI Usage Disclosure

Generative AI was used in two capacities during the development of this project: (1) LLMs are an integral component of the software's parsing and navigation layers, as described in the architecture section; and (2) AI-assisted drafting tools were used to help structure the manuscript and refine language. All technical claims, code, and design decisions were reviewed and verified by the author.

# References
