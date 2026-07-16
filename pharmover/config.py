# -*- coding: utf-8 -*-
"""全局配置与常量"""

import os

# ── SEC EDGAR ──────────────────────────────────────
SEC_BASE_URL = "https://data.sec.gov"
SEC_USER_AGENT = "B.Y.PharmOver/0.1 (biotech-bd-analytics@example.com)"
SEC_CIK_MAP = {
    "ONC":  "0001042047",   # BeiGene
    "BMY":  "0000014272",   # Bristol-Myers Squibb
    "PFE":  "0000078003",   # Pfizer
    "MRK":  "0000310158",   # Merck
    "ABBV": "0001551152",   # AbbVie
    "09626": "0001042047",  # BeiGene HK → same CIK
}

# ── 估值参数 ────────────────────────────────────────
DISCOUNT_RATE = 0.11       # Biotech WACC
TAX_RATE = 0.15            
COGS_PCT = 0.15            # 生物药毛利率 ~85%
SGNA_PCT = 0.25            
PATENT_LIFE_YEARS = 12     # 上市到仿制药侵蚀

# ── 按适应症 × 阶段的 PoS 矩阵 ──────────────────────
POS_MATRIX = {
    "Oncology":     {"Preclinical": 0.03, "Phase I": 0.05, "Phase II": 0.11, "Phase III": 0.42, "NDA/BLA": 0.85, "Approved": 1.00},
    "Neuroscience": {"Preclinical": 0.02, "Phase I": 0.04, "Phase II": 0.08, "Phase III": 0.35, "NDA/BLA": 0.80, "Approved": 1.00},
    "Infectious":   {"Preclinical": 0.08, "Phase I": 0.12, "Phase II": 0.22, "Phase III": 0.58, "NDA/BLA": 0.90, "Approved": 1.00},
    "Rare Disease": {"Preclinical": 0.06, "Phase I": 0.10, "Phase II": 0.25, "Phase III": 0.55, "NDA/BLA": 0.88, "Approved": 1.00},
    "Autoimmune":   {"Preclinical": 0.04, "Phase I": 0.08, "Phase II": 0.15, "Phase III": 0.48, "NDA/BLA": 0.83, "Approved": 1.00},
}

# ── 数据路径 ────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
TRADE_DEALS_CSV = os.path.join(DATA_DIR, "trade_deals.csv")
