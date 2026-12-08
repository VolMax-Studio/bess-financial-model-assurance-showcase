# Claim-to-evidence matrix (corrected for release review)

Every quantitative public claim, with its source in the accepted baselines and its independent check (relying on Claude's independent Gate A / Gate B / Closeout reports for scientific attribution). The reviewed sources are held in private evidence repositories and are available to reviewers on request. Machine-readable values: [evidence/published_values.csv](evidence/published_values.csv).

**Source key**

| Key | Document | Commit / workspace |
|---|---|---|
| G5R1 | `G5_REPORT_R1.md` | G5 `a194e27` |
| GB | Independent Gate B G5 report (Claude) | reviewer workspace for G5 `3932bc3` (`b_indep.py`, `b_ac_econ_pysam8.json`) |
| GBC | Independent G5 closeout R1 (Claude) | reviewer workspace for G5 `a194e27` |
| GA | Independent Gate A report (Claude) | reviewer workspace for S0 `3bdec61` |
| GA5 | Independent Gate A R5 closure (Claude) | reviewer workspace for S0 `f50998f` |
| S0R | `GATE_A_REPORT.md` (author) | S0 `3bdec61`, unchanged through `f50998f` |

| # | Public claim | Value | Source | Independent check | Status |
|---|---|---|---|---|---|
| 1 | Issue was reported upstream as ssc#1202; VolMax did not discover it | — | S0R header; public issue tracker | — | Attribution |
| 2 | S0 population & cycle-level energy decomposition residual | 463 frozen / 442 completed (20 stalls, 1 expected rejection); 425 extended isolated cycles (417 unique + 8 duplicate C5-`iso`, ≤ 5.8 × 10⁻¹⁵ author); 257 frozen `G4-ATTR` cases (≤ 5.08 × 10⁻¹⁵) | S0R §1; GA §1, §4 | GA: 257-case frozen `G4-ATTR` ≤ 5.08 × 10⁻¹⁵, PASS; 417 unique trajectories confirmed | Verified |
| 3 | Constant-OCV, R = 0 control gives 100 % DC RTE | \|ΔRTE\| ≤ 2.84 × 10⁻¹⁴ pp | S0R §1; G5R1 §2 | GA; GB | Verified |
| 4 | S0 M1 preset ΔRTE at 60 / 15 min | −2.20 to −11.05 / −0.63 to −2.91 pp | GA §5 | GA recomputed from traces | Verified with limitations |
| 5 | S0 M2 preset ΔRTE at 60 / 15 min | −2.95 to −11.98 / −0.76 to −3.60 pp | GA §5 | GA | Verified with limitations |
| 6 | Cross-version parity (scoped to recorded fields) | G5: byte-identical on 61/61 traces (22 CSV columns, 10 catalog scalars; unrecorded arrays/runtime excluded). S0: energy columns match; 68/462 pairs differ in `I_chargeable_A` / `P_chargeable_kW` | G5R1 §2 G5-VER; GA F-02 | GB §2; GA §6 F-02 | Verified (scoped) |
| 7 | G5 DC ΔRTE, SAM default 0.25C hourly | −3.223 pp (R=0) / −3.221 pp (R=0.002) | G5R1 §3 | GB 64-pt GL −3.2228 / −3.2210; Richardson −3.2224 / −3.2183 | Verified |
| 8 | G5 DC ΔRTE, SAM default 0.50C hourly | −5.026 pp | G5R1 §3 | GB 64-pt GL −5.0258; Richardson −5.0063 | Verified |
| 9 | G5 DC ΔRTE, "LFP" / "NMC" / flat presets, 0.25C | −2.617 / −3.416 / −0.679 pp | G5R1 §3 | GB 64-pt GL & Richardson (≤ 0.05 pp) | Verified |
| 10 | G5 DC ΔRTE, "NMC" 0.50C hourly | −6.115 pp | G5R1 §3 (single-step control) | GB | Verified |
| 11 | AC RTE = 0.9216 × DC RTE under four conditions | 12 decimals | G5R1 §4 | GB §4 (`b_ac_econ.py`) | Verified (scoped) |
| 12 | AC ΔRTE, SAM default hourly 0.25C / 0.50C | −2.968 / −4.632 pp | G5R1 summary | GB `b_ac_econ_pysam8.json`; recomputed by `break_even_from_rte.py` | Verified |
| 13 | Break-even ratio, SAM default hourly 0.25C | 1.0857 → 1.1218 (+3.33 % rel.) | G5R1 §5 | GB `b_ac_econ_pysam8.json`; recomputed | Verified |
| 14 | Break-even ratio, SAM default hourly 0.50C | 1.0861 → 1.1437 (+5.30 % rel.) | G5R1 §5 | GB `b_ac_econ_pysam8.json`; recomputed | Verified |
| 15 | Break-even sell-price premium (absolute & relative), SAM default hourly 0.25C / 0.50C | 0.25C: 8.57 % → 12.18 % (+3.62 pp; +42.20 % rel.); 0.50C: 8.61 % → 14.37 % (+5.75 pp; +66.80 % rel.) | G5R1 §5 | GB `b_ac_econ_pysam8.json`; GBC (B-F6 closed); recomputed | Verified |
| 16 | Illustrative reversal of modelled energy-only margin classification at 50 / 55 €/MWh, 0.836 MWh | +0.55 € model-consistent / −0.81 € native (not proof of real-world viable arbitrage) | G5R1 §5 | GB §6 (`b_ac_econ_pysam8.json`: +0.5514 / −0.8128 €); GBC C-2; recomputed | Verified (illustrative) |
| 17 | Sign-flip band, SAM default 0.25C | [1.0857, 1.1218) | G5R1 §5 | GB §6; recomputed | Verified |
| 18 | Premium overstatement by timestep, SAM default 0.25C / 0.50C | 0.25C: +3.62 / +0.95 / +0.33 pp (60/15/5 min); 0.50C: +5.75 / +1.80 pp (60/15 min) | G5R1 §5 | GB `b_ac_econ_pysam8.json` (60/15 min); `G5_LITERAL_RESULTS.json`; recomputed | Verified |
| 19 | Trajectory-specific DC bias by timestep & local convergence slopes (Figure 5) | Each timestep compared to its own trajectory-specific reference DC RTE; local 5 → 1 min slopes 0.996–0.998; literal `G5-FINE-REF` FAIL on 3/6 OCV sweeps | G5R1 §3; `G5_LITERAL_RESULTS.json` | GB pairwise slopes & `b_indep.py` | Verified (with preserved FAIL) |
| 20 | 15-min steps remove roughly two thirds to three quarters of the hourly distortion in tested SAM default runs | 68–73 % (AC and DC, SAM default) | derived from rows 7, 8, 12 and G5R1 §3, §5 | arithmetic | Derived (tested regimes only) |
| 21 | Three G5 pre-registered criteria fail | G5-ORACLE, G5-FINE-REF, G5-TRAJ-MATCH | G5R1 §2; `G5_LITERAL_RESULTS.json` | GBC: fresh re-evaluation equals promoted scorecard | Verified |
| 22 | S0 historical scorecard | 6 PASS; G3-ORACLE FAIL; G4-TEL FAIL; G4-CONV conflict | `FROZEN_CRITERIA_LITERAL_RESULTS.json` | GA5 B0 historical | Verified |
| 23 | S0 R5: 32 fixtures × 2 modes, 0 counterexamples | — | — | GA5 §2 | Verified |
| 24 | S0 kernel isolation | not exercised | — | GA5 L-1 | **Unverified** (disclosed) |
| 25 | Figure 1 mechanism illustration | synthetic (shaded excess = endpoint − reference) | `reproduction/endpoint_integration_demo.py`; `scripts/make_figures.py` | self-checking script | Illustrative, not SSC output |
| 26 | Process provenance & AI-agent disclosure | Formal campaigns followed freeze (G5 exploratory probes preceded `ce335b1`); separate AI agents authored & reviewed under one owner (not external human audit) | `G5_R1_CHRONOLOGY_AND_PROVENANCE.md`; `INDEPENDENT_VERIFICATION.md` | GB §1; GBC B-F1/B-F2 | Disclosed |
