# -*- coding: utf-8 -*-
"""
Layer 4: Agentic 交互层 — LLM 的工具箱

这里不写 AI 逻辑——只定义"LLM 能调哪些工具"（Function Calling schema）。
LLM 是 UI 层，你的代码是分析层。
"""

from .tools import TOOL_DEFINITIONS, execute_tool
from .prompts import SYSTEM_PROMPT
