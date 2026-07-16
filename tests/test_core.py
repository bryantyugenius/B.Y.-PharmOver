# -*- coding: utf-8 -*-
"""基础回归测试 — v0.1"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

# Ensure local package is importable
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pharmover import config
from pharmover.engine import (
    Asset, calculate_rnpv, rNPVResult,
    build_sales_ramp, find_comparable_deals, comparable_summary,
    sensitivity_analysis, monte_carlo,
)
from pharmover.knowledge.schema import load_trade_deals, validate_deal, TradeDeal, Modality, DealPhase
from pharmover.knowledge.benchmarks import get_pos, get_royalty_range


class TestAsset:
    def test_asset_creation(self):
        a = Asset("Brukinsa", "Oncology", "Approved", 4000, 2019, 2036)
        assert a.name == "Brukinsa"
        assert a.pos == 1.0  # Approved
        assert a.commercial_years == 17

    def test_asset_pos_lookup(self):
        a = Asset("Test", "Oncology", "Phase II", 1000, 2027, 2039)
        assert a.pos == 0.11

    def test_asset_pos_override(self):
        a = Asset("Test", "Oncology", "Phase II", 1000, 2027, 2039, pos_override=0.25)
        assert a.pos == 0.25


class TestSalesRamp:
    def test_ramp_length(self):
        sales = build_sales_ramp(1000, 10)
        assert len(sales) == 10

    def test_ramp_plateau(self):
        sales = build_sales_ramp(1000, 10)
        assert sales[0] == 300
        assert sales[1] == 650
        assert sales[2] == 850
        assert all(s == 1000 for s in sales[3:])


class TestRNPV:
    def test_basic_rnpv(self):
        a = Asset("Test", "Oncology", "Approved", 1000, 2024, 2036)
        r = calculate_rnpv(a)
        assert isinstance(r, rNPVResult)
        assert r.pos == 1.0
        assert r.rnpv > 0

    def test_ph1_vs_ph3(self):
        a1 = Asset("Early", "Oncology", "Phase I", 1000, 2030, 2042)
        a3 = Asset("Late", "Oncology", "Phase III", 1000, 2026, 2038)
        r1 = calculate_rnpv(a1)
        r3 = calculate_rnpv(a3)
        # Phase III 的 rNPV 应显著高于 Phase I
        assert r3.rnpv > r1.rnpv * 2


class TestComparableDeals:
    def test_load_deals(self):
        df = load_trade_deals()
        assert not df.empty
        assert "modality" in df.columns
        assert "upfront_payment" in df.columns

    def test_filter_by_modality(self):
        df = load_trade_deals()
        adc = find_comparable_deals(df, modality="ADC")
        assert not adc.empty
        assert (adc["modality"] == "ADC").all()

    def test_summary_stats(self):
        df = load_trade_deals()
        comps = find_comparable_deals(df, modality="ADC")
        s = comparable_summary(comps)
        assert s["count"] > 0
        assert s["upfront_median"] > 0


class TestMonteCarlo:
    def test_basic_mc(self):
        a = Asset("Test", "Oncology", "Phase III", 2000, 2026, 2038)
        result = monte_carlo(a, n_simulations=500)
        assert result["mean"] > 0
        assert result["p5"] < result["p95"]
        assert result["median"] > result["p5"]


class TestSensitivity:
    def test_sensitivity_output(self):
        a = Asset("Test", "Oncology", "Phase III", 2000, 2026, 2038)
        sens = sensitivity_analysis(a, param="peak_sales")
        assert len(sens) == 7  # -30% to +30%
        # Base case (0%) should have "--" change
        base = sens[sens["变化"] == "--"]
        assert len(base) == 1


class TestSchema:
    def test_validate_good_deal(self):
        deal = TradeDeal(
            trade_id="TEST-001",
            announcement_date="2025-01-01",
            licensor="TestLicensor",
            licensee="TestLicensee",
            asset_name="TestAsset",
            modality=Modality.ADC,
            target="TEST",
            indication="Cancer",
            therapeutic_area="Oncology",
            phase_at_deal=DealPhase.PHASE_III,
            upfront_payment=100,
            total_deal_value=1000,
            royalty_rate_low=5,
            royalty_rate_high=15,
        )
        errors = validate_deal(deal)
        assert errors == []

    def test_validate_bad_deal(self):
        deal = TradeDeal(
            trade_id="TEST-002",
            announcement_date="",
            licensor="",
            licensee="",
            asset_name="BadDeal",
            modality=Modality.MAB,
            target="BAD",
            indication="Error",
            therapeutic_area="Oncology",
            phase_at_deal=DealPhase.PHASE_I,
            upfront_payment=-10,     # 负数
            total_deal_value=5,      # 小于首付
            royalty_rate_low=25,
            royalty_rate_high=5,     # 下限 > 上限
        )
        errors = validate_deal(deal)
        assert len(errors) >= 4


class TestBenchmarks:
    def test_pos_lookup(self):
        assert get_pos("Oncology", "Approved") == 1.0
        assert get_pos("Oncology", "Phase III") == 0.42
        assert get_pos("Oncology", "Preclinical") == 0.03

    def test_royalty_range(self):
        low, high = get_royalty_range("Oncology", "Phase III")
        assert low > 0
        assert high > low


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
