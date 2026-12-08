# Technical report

**Scope:** SSC battery models as shipped in NLR-PySAM 8.0.0 (SSC 308) and NREL-PySAM 7.1.1.post1 (SSC 306).
**Evidence base:** VolMax S0 (accepted baseline `f50998fa7c083418227bfb54d1068025879f02b9`) and G5 (accepted baseline `a194e276b4fab4db3e4d7ef31b85be2b0405c756`), with their separate AI-agent review reports (internal AI-assisted implementation and separate AI-agent verification under VolMax Studio Lab direction; not an external human audit or institutional certification). This document restates published, reviewed results; it adds no new simulation.

## 1. Mechanism

SSC advances the battery state in discrete steps. Within a step of length Δt at current I, the charge moves from q₀ to q₁. SSC computes DC terminal power from the voltage evaluated at the **end** of the step:

- native: E_k = I · V(q₁) · Δt
- reference: E_k = −∫ V_oc dq − I² R Δt over the same step (evaluated via closed-form antiderivative checked against 64-point Gauss–Legendre quadrature and formula-free fine-step Richardson extrapolation)

On charge with monotonically rising OCV, the end-of-step voltage is the highest in the step, so input energy is overstated; on discharge it is the lowest, so output energy is understated. Both errors lower reported round-trip efficiency (RTE) in those tested rising-OCV closed cycles. For a linear open-circuit voltage with slope m the per-cycle error is ½ m Σ(Δq_k)², which is first order in Δt.

S0 confirmed this decomposition at cycle level to machine precision. Out of 463 frozen cases per environment (442 completed executions, 1 expected rejection, 20 low-SOC power-limit stalls), the 425-case extended isolated closed-cycle population (417 unique trajectories + 8 duplicated C5-`iso` traces, excluding 16 non-isolated C5 native runs and 1 SF-02 boundary probe) showed residual ≤ 5.8 × 10⁻¹⁵ relative (author value), while the 257-case frozen `G4-ATTR` attribution population (C4, M1–M4, `control_mode = 0`) was independently reproduced at ≤ 5.08 × 10⁻¹⁵ (`PASS`). The stricter step-level criterion G3-ORACLE failed literally on 4 steps in 3 cases and remains reported as a failure (§7). With constant OCV and R = 0 the endpoint term vanishes (RTE = 100.000000000000 %).

**Figure 1** ([png](figures/fig1_endpoint_vs_reference_integration.png), [svg](figures/fig1_endpoint_vs_reference_integration.svg)) illustrates the mechanism on a synthetic curve. It is produced by `reproduction/endpoint_integration_demo.py` and is not SSC output.

## 2. Cell-model materiality (S0)

At 10–90 % SOC, 0.20C–1.00C, the DC RTE shortfall attributable to the endpoint term was (author values reproduced by the independent Gate A reviewer):

| Preset (as shipped in SAM) | 60 min | 15 min |
|---|---|---|
| M1 "LFPGraphite" preset | −2.20 to −11.05 pp | −0.63 to −2.91 pp |
| M2 "NMCGraphite" preset | −2.95 to −11.98 pp | −0.76 to −3.60 pp |

The physical I²R loss in the same runs was 0.04–0.22 %. The M1 preset uses voltages (Vfull 4.1 V, Vnom 3.4 V) atypical of LFP and must not be read as LFP behaviour. A flat 3.2 V LFP-like curve stays below 1 pp inside 20–80 % SOC (exploratory, reviewer-run), so materiality is **regime-dependent**. The −11.98 pp maximum is not a general figure.

## 3. System propagation, DC (G5.1)

In SSC's standalone battery system model (`StandaloneBatterySingleOwner`, constant-power dispatch, 10–90 % SOC), the same term propagates into system-level DC RTE. **Figure 2** ([png](figures/fig2_dc_ac_rte_deviation.png)):

| Configuration | ΔRTE_DC at 60 min | Independent Richardson Δt→0 check |
|---|---|---|
| SAM default, R = 0, 0.25C | −3.223 pp | −3.222 pp |
| SAM default, R = 0.002 Ω, 0.25C | −3.221 pp | −3.218 pp |
| SAM default, R = 0.002 Ω, 0.50C | −5.026 pp | −5.006 pp |
| SAM "LFP" shipped preset, 0.25C | −2.617 pp | −2.613 pp |
| SAM "NMC" shipped preset, 0.25C | −3.416 pp | −3.413 pp |
| Flat 3.2 V curve (unvalidated synthetic), 0.25C | −0.679 pp | −0.630 pp |
| Constant-OCV control, R = 0 | 0.000 pp | — |

The independent reviewer's 64-point Gauss–Legendre integration matches the author's values to the stated digits, and formula-free Richardson extrapolation agrees within 0.05 pp.

## 4. System propagation, AC (G5.2)

Under four explicit conditions, AC RTE = 0.9216 × DC RTE to 12 decimal places at 96 % / 96 % conversion. The conditions are: scalar bidirectional efficiencies; no intra-step sign reversal; battery AC terminals excluding auxiliary loads; and matched trajectories for cross-run comparisons. The AC shortfall for the SAM default preset is **−2.968 pp at 0.25C** and **−4.632 pp at 0.50C** (hourly).

Two SAM output fields differ in scope. `average_battery_conversion_efficiency` equals E_ac,dis / E_ac,chg. `average_battery_roundtrip_efficiency` also includes auxiliary system losses. Auxiliary loads lower the grid-meter efficiency further; the battery-terminal AC RTE in the auxiliary cases is unchanged (89.1404 % for the SAM default preset at 0.25C, hourly).

## 5. Energy-only economics (G5.3)

The break-even sell/buy price ratio for one energy cycle is R_BE = 100 / AC_RTE. The break-even premium is (R_BE − 1) × 100 %. **Figure 3** ([png](figures/fig3_break_even_premium.png)):

| Hourly, 96 % / 96 % | R_BE reference → SSC | Premium reference → SSC | Absolute uplift (pp) | Relative premium inflation |
|---|---|---|---|---|
| Constant-OCV control | 1.0851 → 1.0851 | 8.51 % → 8.51 % | 0.00 pp | 0.0 % |
| Flat 3.2 V curve (unvalidated) | 1.0924 → 1.0999 | 9.24 % → 9.99 % | +0.75 pp | +8.1 % |
| SAM "LFP" preset, 0.25C | 1.0856 → 1.1148 | 8.56 % → 11.48 % | +2.92 pp | +34.1 % |
| SAM default, 0.25C | 1.0857 → 1.1218 | 8.57 % → 12.18 % | +3.62 pp | +42.2 % |
| SAM "NMC" preset, 0.25C | 1.0856 → 1.1240 | 8.56 % → 12.40 % | +3.84 pp | +44.9 % |
| SAM default, 0.50C | 1.0861 → 1.1437 | 8.61 % → 14.37 % | +5.75 pp | +66.8 % |

**Figure 4** ([png](figures/fig4_decision_reversal.png)) shows the modelled energy-only margin per cycle as a function of the price ratio for the SAM default preset at 0.25C, with 0.836 MWh AC charged. In the band `1.0857 ≤ ratio < 1.1218` the two accountings reverse sign in modelled energy-only margin classification. At illustrative prices of buy 50 / sell 55 €/MWh the model-consistent margin is +0.55 € and the native margin is −0.81 €. Prices are illustrative, not market data, and do not prove real-world viable arbitrage.

## 6. Timestep sensitivity

**Figure 5** ([png](figures/fig5_resolution_sensitivity.png)). Panel a plots each timestep's DC endpoint bias against its own trajectory-specific reference DC RTE (`DC_RTE_reference(Δt) − DC_RTE_SSC(Δt)`), verified against `G5_LITERAL_RESULTS.json` and Gate B `b_indep.py`. The frozen convergence criterion **`G5-FINE-REF` failed literally** on 3 of 6 OCV sweeps (overall OLS log-log slope `< 0.95` because constant-power dispatch clips partial terminal steps differently across timesteps); asymptotically on the 5 → 1 min interval, local slopes are 0.996–0.998 across all 6 sweeps. The break-even premium overstatement for the SAM default preset falls from +3.62 pp (60 min) to +0.95 pp (15 min) and +0.33 pp (5 min) at 0.25C, and from +5.75 pp to +1.80 pp at 0.50C. Comparing results across timesteps therefore requires accounting for the endpoint term.

## 7. Controls, failures and limitations

- **Negative controls:** constant OCV with R = 0 yields 100.0000 % DC RTE (`|ΔRTE| ≤ 2.84 × 10⁻¹⁴ pp`) and 92.1600 % AC RTE at 96 % / 96 %.
- **Cross-version parity (scoped to recorded fields):** 61 of 61 G5 traces are byte-identical across PySAM 8.0.0 and 7.1.1.post1 strictly on the 22 recorded CSV trace columns and 10 compared catalog scalars (unrecorded SSC arrays such as `I_chargeable` / `P_chargeable` and runtime `elapsed_seconds` are excluded; in S0, energy-accounting columns matched while 68 of 462 trace pairs differed in `I_chargeable_A` / `P_chargeable_kW`).
- **Pre-registered failures preserved:**
  - **S0:** G3-ORACLE and G4-TEL fail. G4-CONV is a recorded specification conflict.
  - **G5:** G5-ORACLE fails on 4 of 58,382 near-zero steps, with all errors ≤ 2.2 × 10⁻¹⁴ kWh. G5-FINE-REF fails on 3 of 6 OCV slopes, an effect of terminal-step clipping. G5-TRAJ-MATCH fails on 1 of 18 matched cases.
- Full list: [LIMITATIONS.md](LIMITATIONS.md).

## 8. Reproduction

`reproduction/` contains a dependency-light demonstrator. It does **not** re-run SSC.

- `endpoint_integration_demo.py` demonstrates the mechanism and its controls on a synthetic curve.
- `break_even_from_rte.py` recomputes every published economic value in §5 from the published break-even ratios and fails if any value disagrees.

The full SSC campaigns are reproducible from the private evidence repositories (pinned wheels by SHA-256, frozen case matrices, run scripts). They are available to clients and reviewers on request.
