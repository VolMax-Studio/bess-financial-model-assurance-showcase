# Same battery. Same prices. Different economic conclusions.

**Independent numerical and financial model assurance for battery energy storage (BESS) — a worked demonstration by VolMax Studio Lab.**

Investment decisions on battery storage are increasingly made from simulation output: round-trip efficiency, energy throughput, and the price spread a project needs before it earns anything. If the simulator counts energy imperfectly, every number built on top of it inherits the error. That error does not have to be large to matter.

This repository shows one concrete case, quantified end to end via AI-assisted implementation and verified by a separate AI review agent under VolMax Studio Lab direction (not an external human audit or institutional certification; see [INDEPENDENT_VERIFICATION.md](INDEPENDENT_VERIFICATION.md)).

![Illustrative decision reversal](figures/fig4_decision_reversal.png)

## What was demonstrated

We studied a numerical-integration issue in the battery model of the open-source **System Advisor Model (SAM) / SSC** simulation core. The issue was already publicly reported in the SSC issue tracker as [ssc#1202](https://github.com/NatLabRockies/ssc/issues/1202) ("Underestimation in Battery power integration from voltage curve"). **VolMax did not discover it.** Our contribution is an independent, reproducible measurement of how far it propagates: from the cell model, through the standalone battery system model, into the efficiency figures and break-even prices an analyst would actually use.

In one tested configuration (SAM's default standalone battery preset, 0.5C, hourly timestep, 96 % / 96 % power conversion):

| What an analyst reads | Effect of the numerical issue |
|---|---|
| AC round-trip efficiency | **−4.63 percentage points** below the model-consistent value |
| Break-even sell/buy price ratio | **+5.30 %** higher than it should be (1.0861 → 1.1437) |
| Break-even sell-price premium | **+5.75 pp (+66.8 % relative)** higher (8.61 % → 14.37 % above the buy price) |

At 0.25C the same preset shows −2.97 pp AC RTE, +3.33 % break-even ratio inflation (1.0857 → 1.1218), and **+3.62 pp (+42.2 % relative)** sell-price premium inflation (8.57 % → 12.18 %). For an illustrative energy-only trade bought at 50 €/MWh and sold at 55 €/MWh (0.836 MWh AC charged), the modelled energy-only margin classification reverses from **+0.55 €** (model-consistent accounting) to **−0.81 €** (native simulator accounting). This illustrates a sign reversal in modelled energy-only margin classification, not proof of real-world viable arbitrage.

These numbers describe a **modelled scenario**, not actual losses incurred by any investor or project. See [LIMITATIONS.md](LIMITATIONS.md).

## Why it matters

- **Efficiency is an input to everything else.** Arbitrage revenue, warranty headroom, degradation budgets and debt sizing all depend on how much energy comes back out.
- **Within the tested closed cycles with monotonically rising OCV, the distortion is systematic and directional.** In every tested rising-OCV regime it lowers reported efficiency and raises the apparent energy-only break-even spread; moving from 60-minute to 15-minute steps cuts the tested hourly distortion by roughly two thirds to three quarters, but does not remove it. No claim is made for arbitrary untested portfolios or non-monotonic dispatch regimes.
- **It hides in plain sight.** The simulator runs without warnings, the outputs look plausible, and two widely used PySAM releases (8.0.0 and 7.1.1.post1) produce byte-identical results across all 22 recorded G5 trace columns and 10 compared catalog scalars (61/61 traces; unrecorded SSC arrays and runtime metadata excluded; in S0, energy columns matched while 68 of 462 trace pairs differed in `I_chargeable_A` / `P_chargeable_kW`).

## How it was verified

The work was run as a staged evidence process with frozen acceptance criteria and separation between AI authoring and AI review agents under VolMax Studio Lab direction (internal AI-agent verification, not an external human audit or institutional certification):

1. **S0 — mechanism.** 463 frozen cases per environment (442 completed executions, 1 expected rejection, 20 low-SOC power-limit stalls); 425 extended isolated closed cycles (417 unique trajectories + 8 duplicated C5-`iso` traces), containing the 257-case frozen `G4-ATTR` attribution population, checked against independently verified analytical and quadrature references. Accepted after five rounds of separate AI-agent review.
2. **G5 — system propagation.** 63 pre-registered cases in SSC's standalone battery system model (formal campaign execution followed the freeze; exploratory API probes preceded it and were not archived), covering DC and AC efficiency, auxiliary loads, timestep and energy-only economics. Verified with limitations by a separate AI review agent using independent code.

Negative controls behave as they should: with a constant open-circuit voltage the distortion is exactly zero. Three pre-registered criteria **failed** and are reported as failures, not reworded. Details: [INDEPENDENT_VERIFICATION.md](INDEPENDENT_VERIFICATION.md).

## Where the conclusions stop

- This is a numerical inconsistency **within SSC's own model**. It is not a physical validation against real cells.
- SAM's battery presets are parameterised voltage equations, not measured chemistries. The "LFP" preset should not be read as LFP behaviour.
- Economics here are **energy only**: no market fees, degradation, availability, NPV or IRR.
- Magnitudes depend on preset, C-rate, timestep and SOC window. The largest values must not be generalised.

## Explore

| Document | For |
|---|---|
| [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md) | Investors, lenders, asset owners |
| [TECHNICAL_REPORT.md](TECHNICAL_REPORT.md) | Modelling teams and technical due-diligence reviewers |
| [INDEPENDENT_VERIFICATION.md](INDEPENDENT_VERIFICATION.md) | How each claim was checked, and what failed |
| [CLAIM_TO_EVIDENCE_MATRIX.md](CLAIM_TO_EVIDENCE_MATRIX.md) | Every public number traced to its source |
| [LIMITATIONS.md](LIMITATIONS.md) | The boundaries of every claim |
| [reproduction/](reproduction/) | A minimal demonstrator you can run in seconds |
| [figures/](figures/) | Publication figures, regenerated by `scripts/make_figures.py` |
| [SERVICES.md](SERVICES.md) | What VolMax offers |

```bash
pip install -r requirements.txt
python reproduction/endpoint_integration_demo.py   # the mechanism, on a synthetic curve
python reproduction/break_even_from_rte.py         # the published economics, recomputed
python scripts/make_figures.py                     # all five figures
```

## Work with us

VolMax Studio Lab provides independent verification of battery simulation, dispatch and financial models: before an investment decision, during technical due diligence, or before a model goes into production.

- **Email:** volmax.core@gmail.com
- **Website:** [www.volmax-studio.rs](https://www.volmax-studio.rs)

VolMax Studio Lab d.o.o., Serbia. Engagements are conducted remotely worldwide, subject to contractual and legal feasibility.

---
*SAM, SSC and PySAM are open-source projects of their upstream developers ([github.com/NatLabRockies](https://github.com/NatLabRockies)), distributed under their own licences. VolMax is not affiliated with or endorsed by the upstream developers. Licensing of this repository: see [LICENSE](LICENSE).*
