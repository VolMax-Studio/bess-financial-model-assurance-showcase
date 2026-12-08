"""Regenerate every figure in ../figures from ../evidence/published_values.csv
and the synthetic demonstrator. Requires numpy and matplotlib.

    python scripts/make_figures.py
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch
from matplotlib.ticker import NullFormatter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "reproduction"))
import endpoint_integration_demo as demo  # noqa: E402

OUT = ROOT / "figures"
CSV = ROOT / "evidence" / "published_values.csv"

REF = "#257de0"     # reference (model-consistent) accounting
NAT = "#f47230"     # native SSC endpoint accounting
INK = "#191919"
INK2 = "#666666"
GRID = "#e6e6e6"
BAND = "#fde3d3"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": INK2,
    "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "legend.frameon": False, "svg.hashsalt": "volmax", "figure.dpi": 100,
})

LABEL = {
    "sam_standalone_default": "SAM StandaloneBattery default",
    "sam_standalone_default_R0": "SAM default, R=0",
    "sam_standalone_default_R0.002": "SAM default, R=0.002 Ω",
    "sam_lfp_shipped": "SAM 'LFP' shipped preset",
    "sam_nmc_shipped": "SAM 'NMC' shipped preset",
    "flat_lfp_3v2_unvalidated": "Flat 3.2 V curve (unvalidated)",
    "const_ocv_R0_control": "Constant-OCV control",
    "CTRL_const_ocv_R0_nonideal96": "Constant-OCV control",
}


def load():
    d = defaultdict(dict)
    with CSV.open(newline="") as fh:
        for r in csv.DictReader(fh):
            d[(r["series"], r["case"], r["c_rate"], r["dt_min"])][r["quantity"]] = float(r["value"])
    return d


def footer(fig, text):
    fig.text(0.01, 0.01, text, fontsize=7.5, color=INK2, ha="left", va="bottom")


def save(fig, name):
    for ext in ("png", "svg"):
        kw = {"dpi": 200} if ext == "png" else {"metadata": {"Date": None}}
        fig.savefig(OUT / f"{name}.{ext}", **kw)
    plt.close(fig)


def fig1():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.25, 1]})
    q = np.linspace(demo.SOC_LO * demo.Q_AH, demo.SOC_HI * demo.Q_AH, 400)
    a.plot(q / demo.Q_AH * 100, demo.ocv_toy(q), color=REF, lw=2, label="Reference: integral of V(q) dq")
    dq = demo.C_RATE * demo.Q_AH * 60 / 60
    edges = np.append(np.arange(q[0], q[-1], dq), q[-1])
    for idx, (q0, q1) in enumerate(zip(edges[:-1], edges[1:])):
        v = demo.ocv_toy(q1)
        q_seg = np.linspace(q0, q1, 80)
        a.fill_between(
            q_seg / demo.Q_AH * 100,
            demo.ocv_toy(q_seg),
            np.full_like(q_seg, v),
            color=NAT,
            alpha=0.28,
            lw=0,
            label="Shaded excess: endpoint − reference integration" if idx == 0 else None,
        )
        a.plot([q0 / demo.Q_AH * 100, q1 / demo.Q_AH * 100], [v, v], color=NAT, lw=2)
    a.plot([], [], color=NAT, lw=2, label="Endpoint: V at end of each 60-min step")
    a.set_xlabel("State of charge during charging (%)")
    a.set_ylabel("Open-circuit voltage (V)")
    a.set_ylim(3.25, 3.95)
    a.set_title("a  Charging energy counted at step endpoints", loc="left", fontsize=10.5, color=INK)
    a.legend(loc="upper left", fontsize=8.5)
    dts = np.array([60, 30, 15, 5, 1])
    errs = np.array([abs(demo.cycle(demo.ocv_toy, demo.ocv_toy_integral, d)[0] - 100) for d in dts])
    b.loglog(dts, errs, "o-", color=NAT, lw=2, ms=7, label="Endpoint accounting")
    b.loglog(dts, errs[0] * dts / 60, "--", color=INK2, lw=1, label="First-order slope (∝ Δt)")
    for d, e in zip(dts, errs):
        b.annotate(f"{e:.2f}", (d, e), textcoords="offset points", xytext=(6, 4), fontsize=8, color=INK)
    b.set_xticks([1, 5, 15, 30, 60], ["1", "5", "15", "30", "60"])
    b.xaxis.set_minor_formatter(NullFormatter())
    b.set_xlabel("Timestep Δt (min)")
    b.set_ylabel("Round-trip efficiency shortfall (pp)")
    b.set_title("b  Error falls in proportion to the timestep", loc="left", fontsize=10.5, color=INK)
    b.legend(loc="upper left", fontsize=8.5)
    fig.suptitle("Endpoint numerical integration versus reference integration (illustrative mechanism)",
                 x=0.01, ha="left", fontsize=12, color=INK)
    footer(fig, "Synthetic OCV curve, R = 0, 0.5C, 10–90 % SOC; exact RTE is 100 %. Not SSC output. "
                "Source: reproduction/endpoint_integration_demo.py")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    save(fig, "fig1_endpoint_vs_reference_integration")


def fig2(d):
    rows = [
        ("DC", "sam_standalone_default_R0", "0.25"), ("DC", "sam_standalone_default_R0.002", "0.25"),
        ("DC", "sam_lfp_shipped", "0.25"), ("DC", "sam_nmc_shipped", "0.25"),
        ("DC", "flat_lfp_3v2_unvalidated", "0.25"), ("DC", "const_ocv_R0_control", "0.25"),
        ("DC", "sam_standalone_default_R0.002", "0.50"), ("DC", "sam_nmc_shipped", "0.50"),
        ("AC", "sam_standalone_default", "0.25"), ("AC", "sam_standalone_default", "0.50"),
    ]
    vals, labels, colors = [], [], []
    for kind, case, c in rows:
        series, qn = ("dc_bias", "delta_DC_RTE") if kind == "DC" else ("ac_bias", "delta_AC_RTE")
        vals.append(d[(series, case, c, "60")][qn])
        labels.append(f"{kind} · {LABEL[case]} · {c}C")
        colors.append(NAT if kind == "DC" else "#6a4ce2")
    fig, ax = plt.subplots(figsize=(10, 5.2))
    y = np.arange(len(vals))[::-1]
    ax.barh(y, vals, color=colors, height=0.62)
    for yi, v in zip(y, vals):
        ax.text(v - 0.08 if v < 0 else 0.08, yi, f"{v:+.3f}" if v else "0.000 (control)",
                va="center", ha="right" if v < 0 else "left", fontsize=8.5, color=INK)
    ax.set_yticks(y, labels, fontsize=8.5)
    ax.axvline(0, color=INK2, lw=1)
    ax.set_xlim(-7.2, 1.6)
    ax.set_xlabel("Deviation of SSC-reported round-trip efficiency from reference (percentage points)")
    ax.grid(axis="y", visible=False)
    ax.legend(handles=[Patch(color=NAT, label="DC round-trip efficiency"),
                       Patch(color="#6a4ce2", label="AC round-trip efficiency, 96 % / 96 % conversion")],
              loc="center left", fontsize=8.5)
    ax.set_title("DC and AC round-trip efficiency deviations, hourly timestep, 10–90 % SOC",
                 loc="left", fontsize=12, color=INK)
    footer(fig, "SAM presets are parameterised OCV equations inside SSC, not measured cells. "
                "Source: G5_REPORT_R1.md §3–4 (commit a194e27), independently verified (Gate B).")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig2_dc_ac_rte_deviation")


def fig3(d):
    cases = [("CTRL_const_ocv_R0_nonideal96", "0.25"), ("flat_lfp_3v2_unvalidated", "0.25"),
             ("sam_lfp_shipped", "0.25"), ("sam_standalone_default", "0.25"),
             ("sam_nmc_shipped", "0.25"), ("sam_standalone_default", "0.50")]
    ref = [(d[("break_even", c, r, "60")]["R_BE_reference"] - 1) * 100 for c, r in cases]
    nat = [(d[("break_even", c, r, "60")]["R_BE_SSC"] - 1) * 100 for c, r in cases]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    x = np.arange(len(cases))
    w = 0.36
    ax.bar(x - w / 2 - 0.01, ref, w, color=REF, label="Reference (model-consistent) accounting")
    ax.bar(x + w / 2 + 0.01, nat, w, color=NAT, label="Native SSC endpoint accounting")
    for xi, r, n in zip(x, ref, nat):
        ax.text(xi - w / 2, r + 0.2, f"{r:.2f}", ha="center", fontsize=8, color=INK)
        ax.text(xi + w / 2, n + 0.2, f"{n:.2f}", ha="center", fontsize=8, color=INK)
        if n - r > 0.01:
            ax.text(xi, max(r, n) + 1.3, f"+{(n / r - 1) * 100:.1f} %", ha="center", fontsize=8.5,
                    color=INK, fontweight="bold")
    short = {"CTRL_const_ocv_R0_nonideal96": "Constant-OCV\ncontrol", "flat_lfp_3v2_unvalidated": "Flat 3.2 V curve\n(unvalidated)",
             "sam_lfp_shipped": "SAM 'LFP'\nshipped preset", "sam_standalone_default": "SAM default\npreset",
             "sam_nmc_shipped": "SAM 'NMC'\nshipped preset"}
    ax.set_xticks(x, [f"{short[c]}\n{r}C" for c, r in cases], fontsize=8.5)
    ax.set_ylabel("Break-even sell-price premium over buy price (%)")
    ax.set_ylim(0, 17.5)
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper left", fontsize=8.5)
    ax.set_title("Required sale-price premium under native and reference accounting (energy only)",
                 loc="left", fontsize=12, color=INK)
    footer(fig, "Premium = (100 / AC_RTE − 1) × 100 %; hourly timestep, 96 % / 96 % conversion; bold = relative "
                "premium inflation.\nSource: G5_REPORT_R1.md §5 (a194e27), independently verified (Gate B). "
                "Energy only: no fees, degradation, NPV or IRR.")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    save(fig, "fig3_break_even_premium")


def fig4(d):
    be = d[("break_even", "sam_standalone_default", "0.25", "60")]
    ex = d[("example", "sam_standalone_default", "0.25", "60")]
    r_ref, r_ssc = be["R_BE_reference"], be["R_BE_SSC"]
    ratio = np.linspace(1.06, 1.16, 200)
    m = lambda r_be: ex["E_AC_in"] * ex["p_buy"] * (ratio / r_be - 1)
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.axvspan(r_ref, r_ssc, color=BAND, lw=0, label="Sign-flip band: the two accountings disagree")
    ax.plot(ratio, m(r_ref), color=REF, lw=2, label="Reference (model-consistent) accounting")
    ax.plot(ratio, m(r_ssc), color=NAT, lw=2, label="Native SSC endpoint accounting")
    ax.axhline(0, color=INK2, lw=1)
    x0 = ex["p_sell"] / ex["p_buy"]
    for rb, col, val, dy in ((r_ref, REF, ex["margin_reference"], 14), (r_ssc, NAT, ex["margin_SSC"], -18)):
        y = ex["E_AC_in"] * ex["p_buy"] * (x0 / rb - 1)
        ax.plot([x0], [y], "o", ms=8, color=col, mec="white", mew=2)
        ax.annotate(f"{val:+.2f} € per cycle", (x0, y), textcoords="offset points", xytext=(10, dy),
                    fontsize=9, color=INK)
    ax.axvline(x0, color=INK2, lw=0.8, ls=":")
    ax.text(x0, ax.get_ylim()[1] * 0.92, " buy 50 €/MWh, sell 55 €/MWh (ratio 1.10)", fontsize=8.5, color=INK2)
    ax.set_xlabel("Sell / buy price ratio")
    ax.set_ylabel("Energy-only margin per cycle (€)")
    ax.legend(loc="lower right", fontsize=8.5)
    ax.set_title("Illustrative reversal of modelled energy-only margin classification",
                 loc="left", fontsize=12, color=INK)
    footer(fig, "SAM default preset, 0.25C, hourly, 96 % / 96 %, 0.836 MWh AC charged. Illustrative prices, not market data;\n"
                "not proof of real-world viable arbitrage or investor loss. Source: Gate B §6; G5_REPORT_R1.md §5.")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save(fig, "fig4_decision_reversal")


def fig5(d):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6))
    sweeps = [("sam_nmc_shipped", "0.25", "#6a4ce2"), ("sam_standalone_default_R0", "0.25", NAT),
              ("sam_lfp_shipped", "0.25", "#00b894"), ("flat_lfp_3v2_unvalidated", "0.25", "#f2a600"),
              ("sam_standalone_default_R0.002", "0.50", "#ec4647")]
    dts = ["60", "15", "5", "1"]
    for case, c, col in sweeps:
        ssc = [d[("dc_sweep", case, c, t)]["DC_RTE_SSC"] for t in dts]
        refv = [d[("dc_sweep", case, c, t)]["DC_RTE_reference"] for t in dts]
        gap = [r - s for r, s in zip(refv, ssc)]
        a.plot([int(t) for t in dts], gap, "o-", color=col, lw=2, ms=6, label=f"{LABEL[case]} · {c}C")
    a.set_xscale("log")
    a.set_xticks([1, 5, 15, 60], ["1", "5", "15", "60"])
    a.xaxis.set_minor_formatter(NullFormatter())
    a.invert_xaxis()
    a.set_xlabel("Timestep (min)")
    a.set_ylabel("Trajectory-specific reference − SSC DC RTE (pp)")
    a.set_title("a  DC endpoint bias by timestep (trajectory-specific ref.)", loc="left", fontsize=10.5, color=INK)
    a.legend(fontsize=7.8, loc="upper right")
    for c, col, mk in (("0.25", REF, "o"), ("0.50", NAT, "s")):
        pts = [(int(t), (d[("break_even", "sam_standalone_default", c, t)]["R_BE_SSC"]
                         - d[("break_even", "sam_standalone_default", c, t)]["R_BE_reference"]) * 100)
               for t in ("60", "15", "5") if ("break_even", "sam_standalone_default", c, t) in d]
        xs, ys = zip(*pts)
        b.plot(xs, ys, marker=mk, color=col, lw=2, ms=7, label=f"SAM default · {c}C")
        for x, y in pts:
            b.annotate(f"+{y:.2f}", (x, y), textcoords="offset points", xytext=(6, 4), fontsize=8, color=INK)
    b.set_xscale("log")
    b.set_xticks([5, 15, 60], ["5", "15", "60"])
    b.xaxis.set_minor_formatter(NullFormatter())
    b.invert_xaxis()
    b.set_xlabel("Timestep (min)")
    b.set_ylabel("Break-even premium overstatement (pp)")
    b.set_title("b  Economic overstatement by timestep", loc="left", fontsize=10.5, color=INK)
    b.legend(fontsize=8.5, loc="upper right")
    fig.suptitle("Resolution sensitivity: trajectory-specific endpoint bias by timestep",
                 x=0.01, ha="left", fontsize=12, color=INK)
    footer(fig, "Panel a uses each timestep's own trajectory-specific reference DC RTE. Literal G5-FINE-REF failed on 3/6 OCV sweeps\n"
                "(overall OLS slope < 0.95 from terminal-step clipping; local 5→1 min slopes 0.996–0.998). Source: Gate B; G5 a194e27.")
    fig.tight_layout(rect=(0, 0.08, 1, 0.95))
    save(fig, "fig5_resolution_sensitivity")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    data = load()
    fig1(); fig2(data); fig3(data); fig4(data); fig5(data)
    print("figures written to", OUT)
