# -*- coding: utf-8 -*-
"""
Layer 2: 数据与知识库层 ★ 核心资产

这一层没有现成工具可借——因为它本身就是"把 BD 领域知识
变成代码可用的结构化数据"。

三个核心模块：
  schema.py   — 交易 Schema 定义 + 字段校验
  benchmarks.py — PoS 矩阵 / 分成率基准 / 可比倍数
"""

from .schema import TradeDeal, validate_deal, load_trade_deals
from .benchmarks import (
    pos_matrix,
    get_pos,
    royalty_benchmarks,
    get_royalty_range,
    comp_multiples,
)
