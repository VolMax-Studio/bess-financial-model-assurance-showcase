"""Recompute the energy-only economics published in the G5 report from the
published break-even ratios, and check them against the published values.

Inputs : ../evidence/published_values.csv (values transcribed from the
         independently reviewed G5 R1 report, commit a194e27).
Outputs: a table on stdout; exit code 1 if any recomputed value disagrees
         with a published value beyond rounding tolerance.

Energy-only scope: no fees, degradation, availability, NPV or IRR.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

CSV = Path(__file__).resolve().parent.parent / "evidence" / "published_values.csv"


def load():
    rows = defaultdict(dict)
    with CSV.open(newline="") as fh:
        for r in csv.DictReader(fh):
            key = (r["series"], r["case"], r["c_rate"], r["dt_min"])
            rows[key][r["quantity"]] = float(r["value"])
    return rows


def premium_pct(r_be):
    """Break-even sell-price premium over the buy price, in percent."""
    return (r_be - 1.0) * 100.0


def ac_rte_pct(r_be):
    """R_BE = 100 / AC_RTE  =>  AC_RTE = 100 / R_BE."""
    return 100.0 / r_be


def margin_eur(e_in_mwh, p_buy, p_sell, ac_rte):
    """Energy-only margin of one cycle: sell discharged AC energy, buy charged AC energy."""
    return e_in_mwh * (p_sell * ac_rte / 100.0 - p_buy)


def main():
    rows = load()
    failures = []
    print(f"{'case':34s} {'C':>5s} {'dt':>3s} {'AC_ref%':>8s} {'AC_SSC%':>8s} "
          f"{'dAC pp':>7s} {'prem_ref%':>9s} {'prem_SSC%':>9s} {'rel_prem%':>9s}")
    rel = {}
    for (series, case, c, dt), q in sorted(rows.items()):
        if series != "break_even":
            continue
        ref, ssc = q["R_BE_reference"], q["R_BE_SSC"]
        a_ref, a_ssc = ac_rte_pct(ref), ac_rte_pct(ssc)
        p_ref, p_ssc = premium_pct(ref), premium_pct(ssc)
        rel_prem = (p_ssc / p_ref - 1.0) * 100.0
        rel[(case, c, dt)] = (a_ssc - a_ref, (ssc / ref - 1) * 100, rel_prem)
        print(f"{case:34s} {c:>5s} {dt:>3s} {a_ref:8.3f} {a_ssc:8.3f} {a_ssc - a_ref:7.3f} "
              f"{p_ref:9.4f} {p_ssc:9.4f} {rel_prem:9.2f}")

    # Published headline values (G5_REPORT_R1.md summary and s5).
    checks = [
        ("dAC 0.25C dt60", rel[("sam_standalone_default", "0.25", "60")][0], -2.968, 0.0015),
        ("dAC 0.50C dt60", rel[("sam_standalone_default", "0.50", "60")][0], -4.632, 0.0015),
        ("rel R_BE 0.25C", rel[("sam_standalone_default", "0.25", "60")][1], 3.33, 0.006),
        ("rel R_BE 0.50C", rel[("sam_standalone_default", "0.50", "60")][1], 5.30, 0.006),
        ("rel premium 0.25C", rel[("sam_standalone_default", "0.25", "60")][2], 42.20, 0.006),
        ("rel premium 0.50C", rel[("sam_standalone_default", "0.50", "60")][2], 66.80, 0.006),
    ]
    ex = rows[("example", "sam_standalone_default", "0.25", "60")]
    be = rows[("break_even", "sam_standalone_default", "0.25", "60")]
    m_ref = margin_eur(ex["E_AC_in"], ex["p_buy"], ex["p_sell"], ac_rte_pct(be["R_BE_reference"]))
    m_ssc = margin_eur(ex["E_AC_in"], ex["p_buy"], ex["p_sell"], ac_rte_pct(be["R_BE_SSC"]))
    checks += [
        ("margin reference EUR", m_ref, ex["margin_reference"], 0.006),
        ("margin SSC EUR", m_ssc, ex["margin_SSC"], 0.006),
    ]
    print()
    for name, got, want, tol in checks:
        ok = abs(got - want) <= tol
        print(f"{'OK  ' if ok else 'FAIL'} {name:22s} recomputed={got:+.4f} published={want:+.4f}")
        if not ok:
            failures.append(name)
    print(f"\nprice ratio 1.10 lies in the sign-flip band "
          f"[{be['R_BE_reference']:.4f}, {be['R_BE_SSC']:.4f}): "
          f"{be['R_BE_reference'] <= 1.10 < be['R_BE_SSC']}")
    if failures:
        print("MISMATCH:", ", ".join(failures))
        return 1
    print("ALL PUBLISHED ECONOMIC VALUES REPRODUCED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
