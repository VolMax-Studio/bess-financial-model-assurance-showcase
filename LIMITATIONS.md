# Limitations

Read every number in this repository with these boundaries.

## What the evidence is

1. **Numerical consistency, not physical validation.** The reference is SSC's own parameterised OCV equation evaluated via independently checked numerical references (closed-form antiderivative checked against 64-point Gauss–Legendre quadrature and formula-free fine-step Richardson extrapolation). No laboratory cell or field system was measured. The finding is that SSC's energy accounting is inconsistent with SSC's own voltage model.
2. **Presets are equations, not chemistries.** SAM's "LFPGraphite", "NMCGraphite", "LFP" and "NMC" presets are parameterised open-circuit-voltage equations. The LFPGraphite preset in particular is not LFP-like. The flat 3.2 V curve is a synthetic, unvalidated control.
3. **Tested regimes only.**
   - SOC windows: 10–90 % (S0 also 0–100 %).
   - C-rates: 0.20–1.00C (S0) and 0.25–0.50C (G5).
   - Timesteps: 1–60 min.
   - Conversion: 96 % / 96 %.
   - Dispatch: constant current or constant power, plus one author-configured manual schedule.

   Magnitudes outside these regimes are not claimed. The largest S0 value (−11.98 pp) must not be generalised.
4. **Energy-only economics.** Break-even ratios and margins ignore market fees, network charges, degradation, availability, ancillary revenues, taxes, financing, NPV and IRR. The 50 / 55 €/MWh example uses illustrative prices, not market data.
5. **No loss claims.** Nothing here shows that any investor, lender, developer or project has lost money, or that any commercial model uses the affected configuration.

## Software scope

6. Tested builds: NLR-PySAM 8.0.0 (SSC 308) and NREL-PySAM 7.1.1.post1 (SSC 306), Linux x86-64. Linkage to a specific upstream SSC commit is unverified beyond the build information reported by the library. Later or earlier releases may differ.
7. Results are conditional on SSC's realised current sequence. Clipped final steps and the power-mode solver change realised currents. A formula-free reference differs from the author's definition by up to 0.46 pp in one S0 power-mode case. No materiality class changes.

## Process limitations

8. **G5 pre-freeze probing.** Exploratory probes informed the frozen G5 records and were not archived.
9. **G5 post-execution evaluator.** The G5 evaluator was finalised after execution. Only the independent re-derivation carries verification weight.
10. **Preserved failures.**
    - S0: G3-ORACLE FAIL, G4-TEL FAIL, G4-CONV specification conflict.
    - G5: G5-ORACLE, G5-FINE-REF and G5-TRAJ-MATCH FAIL.
11. **S0 workspace kernel isolation** is independently unverified (host security policy prevented the sandbox from running; the launcher failed closed).
12. **S0 fresh-mode coverage** excludes 20 incomplete cases per environment (SSC low-SOC power-limit stalls, preserved as failures).
13. **AI-assisted implementation and verification.** Authoring and verification were carried out by separate AI agents operating under the same owner (VolMax Studio Lab). This is internal AI-agent separation, not an external human third-party audit or institutional certification.

## What this repository does not contain

- No market price data and no results derived from market price data.
- No SSC runs; the full evidence packages are held privately and available to reviewers on request.
- No modification of SSC or PySAM.
