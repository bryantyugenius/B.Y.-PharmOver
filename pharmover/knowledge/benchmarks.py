# -*- coding: utf-8 -*-
"""
基准数据库：PoS 矩阵 / 分成率基准 / 可比倍数

这些不是从论文里抄的数，而是基于 BD 领域实践整理的结构化参照系。
用户可以修改这些值、添加自己的数据——完全透明。
"""

from pharmover import config

# ── PoS 矩阵（按治疗领域 × 临床阶段）──────────────────
pos_matrix = config.POS_MATRIX


def get_pos(therapeutic_area: str, phase: str) -> float:
    """
    查询某治疗领域 × 临床阶段的成功概率。
    
    Args:
        therapeutic_area: Oncology / Neuroscience / Infectious / Rare Disease / Autoimmune
        phase: Preclinical / Phase I / Phase II / Phase III / NDA/BLA / Approved
    Returns:
        PoS (0.0 ~ 1.0)
    """
    return pos_matrix.get(therapeutic_area, {}).get(phase, 0.05)


# ── 分成率基准（按治疗领域 × 阶段）──────────────────
# 数据来源：行业报告 + 公开交易条款提取后的聚合统计
royalty_benchmarks = {
    ("Oncology",    "Preclinical"): (0.0, 2.0),
    ("Oncology",    "Phase I"):     (1.0, 5.0),
    ("Oncology",    "Phase II"):    (3.0, 10.0),
    ("Oncology",    "Phase III"):   (8.0, 15.0),
    ("Oncology",    "Approved"):    (12.0, 25.0),
    ("Autoimmune",  "Phase II"):    (5.0, 12.0),
    ("Autoimmune",  "Phase III"):   (8.0, 18.0),
    ("Infectious",  "Phase III"):   (6.0, 14.0),
    ("Neuroscience","Phase III"):   (7.0, 16.0),
    ("Rare Disease","Phase II/III"):(8.0, 20.0),
}


def get_royalty_range(therapeutic_area: str, phase: str, default=(5.0, 12.0)) -> tuple:
    """查询分成率基准范围"""
    return royalty_benchmarks.get((therapeutic_area, phase), default)


# ── 可比公司估值倍数 ─────────────────────────────────
# EV / Peak Sales（按 Modality）
comp_multiples = {
    "small_molecule": (2.0, 4.0),     # 小分子：倍数最低
    "mAb":           (3.0, 6.0),      # 单抗：中位
    "ADC":           (4.0, 8.0),      # ADC：溢价
    "bispecific":    (4.0, 8.0),      # 双抗：高溢价
    "cell_therapy":  (5.0, 10.0),     # 细胞治疗：最高溢价
    "gene_therapy":  (4.0, 9.0),
    "mRNA":          (3.0, 7.0),
    "peptide":       (2.0, 5.0),
    "RDC":           (4.0, 8.0),
    "PROTAC":        (4.0, 8.0),
}
