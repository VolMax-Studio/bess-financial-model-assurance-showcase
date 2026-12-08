# Executive summary

**Audience:** investors, lenders, asset owners and their technical advisers.
**Status:** demonstration of method. All figures refer to modelled scenarios, not to any real project.

## The question

When a battery storage business case is built from simulation output, how much can a purely numerical modelling choice move the economic conclusion, and can that be measured independently?

## The answer in one case

We took a known, publicly reported numerical issue in the battery model of the open-source SAM/SSC simulator ([ssc#1202](https://github.com/NatLabRockies/ssc/issues/1202), not discovered by VolMax) and measured, under frozen rules and independent review, how far it travels.

| Tested scenario: SAM default standalone battery preset, hourly timestep, 96 % / 96 % conversion | 0.25C | 0.50C |
|---|---|---|
| AC round-trip efficiency understated by | 2.97 pp | 4.63 pp |
| Break-even sell/buy price ratio (reference → SSC) | 1.0857 → 1.1218 (+3.33 %) | 1.0861 → 1.1437 (+5.30 %) |
| Break-even sell-price premium (reference → SSC) | 8.57 % → 12.18 % (+3.62 pp; +42.2 % rel.) | 8.61 % → 14.37 % (+5.75 pp; +66.8 % rel.) |

The sell-price premium is the energy-only spread a cycle needs above its purchase price just to recover conversion losses. At 0.50C the native model asks for a 14.37 % premium where 8.61 % is model-consistent (+5.75 pp absolute, +66.8 % relative); at 0.25C it asks for 12.18 % vs 8.57 % (+3.62 pp absolute, +42.2 % relative).

**Modelled classification impact (illustrative):** buy at 50 €/MWh, sell at 55 €/MWh, one cycle of 0.836 MWh AC charged at 0.25C. Model-consistent accounting: **+0.55 €**. Native simulator accounting: **−0.81 €**. Any price ratio in `[1.0857, 1.1218)` reverses the modelled energy-only margin classification in the same way (this is not proof of real-world viable arbitrage).

## What this means for a decision maker

- A screening model can **reverse a modelled energy-only arbitrage margin classification** or misstate break-even thresholds without any visible warning.
- Across the tested rising-OCV closed cycles, the effect is **systematic and directional** (not zero-mean noise). Magnitudes depend on preset, C-rate, timestep and SOC window; no claim is made for arbitrary untested portfolios or dispatch regimes.
- It is **timestep-dependent**: moving from hourly to 15-minute resolution removes most, not all, of the tested distortion. Results computed at different resolutions are not directly comparable.
- It was invisible to version comparison across the recorded G5 outputs: PySAM 8.0.0 and 7.1.1.post1 produce byte-identical results on all 22 recorded G5 trace columns and 10 compared catalog scalars (61/61 traces; unrecorded SSC arrays and runtime metadata excluded; in S0, energy columns matched while 68 of 462 trace pairs differed in charge-limit outputs).

## What this does not mean

- No investor, fund or project is shown to have lost money, and no real-world trade is shown to be commercially viable.
- No physical battery was tested; the reference is SSC's own parameterised OCV equation evaluated via independently checked numerical references (closed-form antiderivative verified against 64-point Gauss–Legendre quadrature and formula-free Richardson extrapolation).
- No NPV, IRR, fees, degradation or availability are modelled.
- The magnitudes apply to the tested presets, C-rates, timesteps and SOC windows only.

## Why the result can be trusted as far as it goes

- Formal campaign execution followed a version-controlled SHA-256 freeze of hypotheses, acceptance criteria and case matrices (note: in G5, exploratory API probes preceded the formal freeze and informed schema/behaviour records; those probes were not archived).
- Implementation and verification were performed by separate AI agents under VolMax Studio Lab direction, with the review agent re-deriving central numbers using independent code and independently downloaded software (internal AI-agent verification, not an external human audit or institutional certification).
- Failed criteria are reported as failures (three in G5), and every limitation travels with the claim.
- Every public number traces to a committed source: [CLAIM_TO_EVIDENCE_MATRIX.md](CLAIM_TO_EVIDENCE_MATRIX.md).

## What VolMax offers

Independent verification of battery simulation, dispatch and financial models before capital is committed. See [SERVICES.md](SERVICES.md) or contact volmax.core@gmail.com.
