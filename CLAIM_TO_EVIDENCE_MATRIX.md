# Claim-to-evidence matrix

Every quantitative public claim, with its source in the accepted baselines and its independent check. The reviewed sources are held in private evidence repositories and are available to reviewers on request. Machine-readable values: [evidence/published_values.csv](evidence/published_values.csv).

**Source key**

| Key | Document | Commit / workspace |
|---|---|---|
| G5R1 | `G5_REPORT_R1.md` | G5 `a194e27` |
| GB | Independent Gate B G5 report | reviewer workspace for G5 `3932bc3` |
| GBC | Independent G5 closeout R1 | reviewer workspace for G5 `a194e27` |
| GA | Independent Gate A report | reviewer workspace for S0 `3bdec61` |
| GA5 | Independent Gate A R5 closure | reviewer workspace for S0 `f50998f` |
| S0R | `GATE_A_REPORT.md` (author) | S0 `3bdec61`, unchanged through `f50998f` |

| # | Public claim | Value | Source | Independent check | Status |
|---|---|---|---|---|---|
| 1 | Issue was reported upstream as ssc#1202; VolMax did not discover it | — | S0R header; public issue tracker | — | Attribution |
| 2 | Cycle-level energy decomposition residual | ≤ 5.8 × 10⁻¹⁵ rel (425 cycles) | S0R §1 | GA: frozen 257-case population ≤ 5.08 × 10⁻¹⁵, PASS | Verified |
| 3 | Constant-OCV, R = 0 control gives 100 % DC RTE | \|ΔRTE\| ≤ 2.84 × 10⁻¹⁴ pp | S0R §1; G5R1 §2 | GA; GB | Verified |
| 4 | S0 M1 preset ΔRTE at 60 / 15 min | −2.20 to −11.05 / −0.63 to −2.91 pp | GA §5 | GA recomputed from traces | Verified with limitations |
| 5 | S0 M2 preset ΔRTE at 60 / 15 min | −2.95 to −11.98 / −0.76 to −3.60 pp | GA §5 | GA | Verified with limitations |
| 6 | Cross-version parity | byte-identical, 61/61 G5 traces | G5R1 §2 G5-VER | GB | Verified (recorded outputs only) |
| 7 | G5 DC ΔRTE, SAM default 0.25C hourly | −3.223 pp | G5R1 §3 | GB 64-pt GL −3.2228; Richardson −3.2224 | Verified |
| 8 | G5 DC ΔRTE, SAM default 0.50C hourly | −5.026 pp | G5R1 §3 | GB −5.0258; Richardson −5.0063 | Verified |
| 9 | G5 DC ΔRTE, "LFP" / "NMC" / flat presets, 0.25C | −2.617 / −3.416 / −0.679 pp | G5R1 §3 | GB | Verified |
| 10 | G5 DC ΔRTE, "NMC" 0.50C hourly | −6.115 pp | G5R1 §3 (single-step control) | GB | Verified |
| 11 | AC RTE = 0.9216 × DC RTE under four conditions | 12 decimals | G5R1 §4 | GB §4 | Verified (scoped) |
| 12 | AC ΔRTE, SAM default hourly 0.25C / 0.50C | −2.968 / −4.632 pp | G5R1 summary | GB; recomputed by `break_even_from_rte.py` | Verified |
| 13 | Break-even ratio, SAM default hourly 0.25C | 1.0857 → 1.1218 (+3.33 %) | G5R1 §5 | GB §6; recomputed | Verified |
| 14 | Break-even ratio, SAM default hourly 0.50C | 1.0861 → 1.1437 (+5.30 %) | G5R1 §5 | GB §6; recomputed | Verified |
| 15 | Relative premium inflation 0.25C / 0.50C | +42.20 % / +66.80 % | G5R1 §5 | GBC (B-F6 closed); recomputed | Verified |
| 16 | Illustrative margin at 50 / 55 €/MWh, 0.836 MWh | +0.55 € model-consistent / −0.81 € native | G5R1 §5 | GB §6; GBC C-2 wording; recomputed | Verified (illustrative) |
| 17 | Sign-flip band, SAM default 0.25C | [1.0857, 1.1218) | G5R1 §5 | recomputed | Verified |
| 18 | Premium overstatement by timestep, SAM default 0.25C | +3.62 / +0.95 / +0.33 pp at 60 / 15 / 5 min | G5R1 §5 | recomputed from ratios | Verified |
| 19 | Local convergence slopes 5 → 1 min | 0.996–0.998 | G5R1 §3 | GB pairwise slopes | Verified |
| 20 | 15-min steps remove roughly two thirds to three quarters of the hourly distortion | 68–73 % (AC and DC, SAM default) | derived from rows 7, 8, 12 and G5R1 §3, §5 | arithmetic | Derived |
| 21 | Three G5 pre-registered criteria fail | G5-ORACLE, G5-FINE-REF, G5-TRAJ-MATCH | G5R1 §2; `G5_LITERAL_RESULTS.json` | GBC: fresh re-evaluation equals promoted scorecard | Verified |
| 22 | S0 historical scorecard | 6 PASS; G3-ORACLE FAIL; G4-TEL FAIL; G4-CONV conflict | `FROZEN_CRITERIA_LITERAL_RESULTS.json` | GA5 B0 historical | Verified |
| 23 | S0 R5: 32 fixtures × 2 modes, 0 counterexamples | — | — | GA5 §2 | Verified |
| 24 | S0 kernel isolation | not exercised | — | GA5 L-1 | **Unverified** (disclosed) |
| 25 | Figure 1 mechanism illustration | synthetic | `reproduction/endpoint_integration_demo.py` | self-checking script | Illustrative, not SSC output |
