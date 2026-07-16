# -*- coding: utf-8 -*-
"""
Layer 1: 数据获取层 — 不写业务逻辑，对成熟 API 做薄封装。

原则：这 300 行只做 Pipeline 编排和字段映射，实际的 API 调用和
格式转换都交给底层库或标准 REST API。
"""

import requests
import time
from pharmover import config


def _headers() -> dict:
    return {"User-Agent": config.SEC_USER_AGENT, "Accept": "application/json"}


def _strip_cik(cik: str) -> str:
    """某些 SEC API 需要无前导零的 CIK"""
    return str(int(cik))


def get_company_facts(cik: str) -> dict:
    """
    获取公司 XBRL 事实数据。
    注意：部分境外注册公司（Cayman/Bermuda）可能无 XBRL companyfacts。
    """
    # 尝试无前导零格式
    url = f"{config.SEC_BASE_URL}/api/xbrl/companyfacts/CIK{_strip_cik(cik)}.json"
    resp = requests.get(url, headers=_headers())
    if resp.status_code == 404:
        # fallback: padded format
        url = f"{config.SEC_BASE_URL}/api/xbrl/companyfacts/CIK{cik}.json"
        resp = requests.get(url, headers=_headers())
    resp.raise_for_status()
    return resp.json()


def get_company_submissions(cik: str) -> dict:
    """获取公司所有 filing 元数据列表。padded CIK 格式。"""
    url = f"{config.SEC_BASE_URL}/submissions/CIK{cik}.json"
    resp = requests.get(url, headers=_headers())
    resp.raise_for_status()
    return resp.json()


def fetch_latest_10k(cik: str) -> dict | None:
    """找到最近一份 10-K 的元数据"""
    subs = get_company_submissions(cik)
    recent = subs.get("filings", {}).get("recent", {})
    forms = recent.get("form", [])
    for i, form in enumerate(forms):
        if form == "10-K":
            return {
                "form": form,
                "filing_date": recent["filingDate"][i],
                "accession_number": recent["accessionNumber"][i],
                "primary_document": recent["primaryDocument"][i],
            }
    return None


def fetch_recent_8k(cik: str, limit: int = 10) -> list[dict]:
    """获取最近 N 份 8-K（授权交易通常在 8-K 中披露）"""
    subs = get_company_submissions(cik)
    recent = subs.get("filings", {}).get("recent", {})
    forms = recent.get("form", [])
    results = []
    for i, form in enumerate(forms):
        if form == "8-K" and len(results) < limit:
            results.append({
                "form": form,
                "filing_date": recent["filingDate"][i],
                "accession_number": recent["accessionNumber"][i],
            })
    return results


def get_financial_snapshot(cik: str) -> dict:
    """
    从 SEC 获取关键财务指标。
    优先 XBRL companyfacts（标准化字段），
    不可用时 fallback 到 submissions 元数据。
    """
    defaults = {
        "revenue": None, "rd_expense": None, "net_income_loss": None,
        "cash": None, "total_assets": None,
        "company_name": None, "cik": cik,
    }
    
    try:
        facts = get_company_facts(cik)
    except Exception:
        # XBRL 不可用 → 至少返回公司基本信息
        try:
            subs = get_company_submissions(cik)
            defaults["company_name"] = subs.get("name")
        except Exception:
            pass
        return defaults

    us_gaap = facts.get("facts", {}).get("us-gaap", {})

    def _latest_value(tag: str) -> float | None:
        data = us_gaap.get(tag, {})
        units = data.get("units", {})
        entries = units.get("USD", [])
        if entries:
            sorted_entries = sorted(entries, key=lambda x: x.get("end", ""), reverse=True)
            return sorted_entries[0].get("val")
        return None

    defaults["revenue"] = _latest_value("Revenues")
    defaults["rd_expense"] = _latest_value("ResearchAndDevelopmentExpense")
    defaults["net_income_loss"] = _latest_value("NetIncomeLoss")
    defaults["cash"] = _latest_value("CashAndCashEquivalentsAtCarryingValue")
    defaults["total_assets"] = _latest_value("Assets")
    return defaults
