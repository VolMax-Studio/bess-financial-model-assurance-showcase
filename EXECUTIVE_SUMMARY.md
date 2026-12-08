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
| Break-even sell/buy price ratio overstated by | 3.33 % | 5.30 % |
| Break-even sell-price premium overstated by | 42.2 % | 66.8 % |

The sell-price premium is the margin a project needs above its purchase price just to recover conversion losses. A 66.8 % overstatement means the model asks for a spread of 14.37 % where 8.61 % would be model-consistent.

**Decision impact (illustrative):** buy at 50 €/MWh, sell at 55 €/MWh, one cycle of 0.836 MWh charged at 0.25C. Model-consistent accounting: **+0.55 €**. Native simulator accounting: **−0.81 €**. Any price ratio between 1.0857 and 1.1218 flips sign in the same way.

## What this means for a decision maker

- A screening model can **reject viable arbitrage** or misstate break-even thresholds without any visible error.
- The effect is **systematic and directional**, so it does not average out across a portfolio of runs.
- It is **timestep-dependent**: moving from hourly to 15-minute resolution removes most, not all, of it. Results computed at different resolutions are not directly comparable.
- It was invisible to version comparison: two PySAM releases agree to the last byte.

## What this does not mean

- No investor, fund or project is shown to have lost money.
- No physical battery was tested; the reference is the simulator's own voltage model, integrated exactly.
- No NPV, IRR, fees, degradation or availability are modelled.
- The magnitudes apply to the tested presets, C-rates, timesteps and SOC windows only.

## Why the result can be trusted as far as it goes

- Hypotheses and acceptance criteria were frozen in version control **before** any simulation.
- Separate reviewers re-derived the central numbers with their own code and independently downloaded software.
- Failed criteria are reported as failures (three in G5), and every limitation travels with the claim.
- Every public number traces to a committed source: [CLAIM_TO_EVIDENCE_MATRIX.md](CLAIM_TO_EVIDENCE_MATRIX.md).

## What VolMax offers

Independent verification of battery simulation, dispatch and financial models before capital is committed. See [SERVICES.md](SERVICES.md) or contact volmax.core@gmail.com.
