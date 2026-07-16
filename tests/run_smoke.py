# -*- coding: utf-8 -*-
"""冒烟测试：不用 pytest，直接跑核心逻辑验证"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pharmover.engine import (
    Asset, calculate_rnpv, build_sales_ramp,
    find_comparable_deals, comparable_summary,
    sensitivity_analysis, monte_carlo,
)
from pharmover.knowledge.schema import load_trade_deals, validate_deal, TradeDeal, Modality, DealPhase
from pharmover.knowledge.benchmarks import get_pos

passed = 0
failed = 0

def check(desc, condition):
    global passed, failed
    if condition:
        print(f"  [PASS] {desc}")
        passed += 1
    else:
        print(f"  [FAIL] {desc}")
        failed += 1

print("=== Asset & PoS ===")
a = Asset("Brukinsa", "Oncology", "Approved", 4000, 2019, 2036)
check("Approved PoS = 100%", a.pos == 1.0)
check("commercial_years = 17", a.commercial_years == 17)

a2 = Asset("Test", "Oncology", "Phase II", 1000, 2027, 2039)
check("Phase II PoS = 11%", a2.pos == 0.11)

print("\n=== Sales Ramp ===")
s = build_sales_ramp(1000, 10)
check("Y1 = 30%", s[0] == 300)
check("Y2 = 65%", s[1] == 650)
check("Y3 = 85%", s[2] == 850)
check("Y4+ plateau", all(x == 1000 for x in s[3:]))

print("\n=== rNPV Calculation ===")
r = calculate_rnpv(a)
check("rNPV > 0", r.rnpv > 0)
print(f"    Brukinsa rNPV = ${r.rnpv:.0f}M")

a1 = Asset("Early", "Oncology", "Phase I", 1000, 2030, 2042)
a3 = Asset("Late", "Oncology", "Phase III", 1000, 2026, 2038)
r1 = calculate_rnpv(a1)
r3 = calculate_rnpv(a3)
check("Phase III rNPV > Phase I * 2", r3.rnpv > r1.rnpv * 2)

print("\n=== Trade Deals ===")
df = load_trade_deals()
check("deals loaded", not df.empty)
print(f"    Records: {len(df)}")

adc = find_comparable_deals(df, modality="ADC")
check("ADC filter works", not adc.empty)
s = comparable_summary(adc)
check("ADC count > 0", s["count"] > 0)
print(f"    ADC upfront median: ${s['upfront_median']:.0f}M")

print("\n=== Monte Carlo ===")
mc = monte_carlo(a, n_simulations=500)
check("mean > 0", mc["mean"] > 0)
check("p5 < p95", mc["p5"] < mc["p95"])

print("\n=== Sensitivity ===")
sens = sensitivity_analysis(a, param="peak_sales")
check("7 rows (-30% to +30%)", len(sens) == 7)

print("\n=== Schema Validation ===")
good = TradeDeal(
    trade_id="T-001", announcement_date="2025-01-01",
    licensor="L1", licensee="L2", asset_name="A1",
    modality=Modality.ADC, target="T1", indication="Cancer",
    therapeutic_area="Oncology", phase_at_deal=DealPhase.PHASE_III,
    upfront_payment=100, total_deal_value=1000,
    royalty_rate_low=5, royalty_rate_high=15,
)
check("good deal passes", validate_deal(good) == [])

bad = TradeDeal(
    trade_id="T-BAD", announcement_date="",
    licensor="", licensee="", asset_name="Bad",
    modality=Modality.MAB, target="X", indication="Err",
    therapeutic_area="Oncology", phase_at_deal=DealPhase.PHASE_I,
    upfront_payment=-10, total_deal_value=5,
    royalty_rate_low=25, royalty_rate_high=5,
)
check("bad deal catches errors", len(validate_deal(bad)) >= 4)

print(f"\n{'='*40}")
print(f"Results: {passed} passed, {failed} failed")
if failed == 0:
    print("ALL CORE TESTS PASSED")
else:
    print("SOME TESTS FAILED — review above")
