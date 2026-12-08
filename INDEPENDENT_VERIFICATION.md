# Independent verification

## Process

Each stage followed the same discipline:

1. Hypotheses, acceptance criteria and the case matrix were committed and SHA-256 hashed **before formal campaign execution** (note: in G5, exploratory API probes preceded the formal freeze commit `ce335b1` and informed schema/behaviour records; those probes were not archived — see disclosures below).
2. An AI implementation agent ran the formal campaign and produced an evidence package with SHA-256 manifests.
3. A separate AI review agent worked in its own clean workspace using independently downloaded software (verified against recorded wheel hashes) and its own reference code, re-deriving central results and testing the evidence with mutation and admission challenges.
4. Findings went back to the authoring agent for remediation. Frozen criteria and historical evidence were never edited; remediations were added as new commits and re-reviewed.

**Disclosure of AI-assisted roles and non-certification.** Implementation and review roles were carried out by separate AI agents working under the direction of VolMax Studio Lab. **This is internal AI-assisted implementation with separate AI-agent verification under a single owner — NOT an external human third-party audit or institutional certification.**

| Stage | AI Implementation Agent | Separate AI Review Agent |
|---|---|---|
| S0 | Astra | Claude (Gate A and its R4/R5 closures) |
| G5 | Ananke / Antigravity | Claude (Gate B and its closeout) |

Review agents did not implement the work they reviewed. Acceptance of a baseline for publication is the decision of the human owner of VolMax Studio Lab; review dispositions do not authorise publication by themselves.

## Dispositions

| Stage | Accepted baseline | Independent disposition |
|---|---|---|
| S0 — cell-model mechanism | `f50998fa7c083418227bfb54d1068025879f02b9` | Gate A: **VERIFIED WITH LIMITATIONS**. R5 targeted closure: **accepted — no remaining publication-blocking evidence-integrity finding; kernel isolation remains independently unverified** |
| G5 — system propagation | `a194e276b4fab4db3e4d7ef31b85be2b0405c756` | Gate B: **VERIFIED WITH LIMITATIONS**. Closeout: **CLOSED — ready for publication review, with two low documentation corrections** |

The two G5 documentation corrections are reflected in this showcase:

- **C-2:** the +0.55 € margin is described as *model-consistent (endpoint-corrected) accounting*, never as "true physical operation".
- **C-1:** the reviewer script paths are not reproduced here.

## What the reviewers re-derived independently

- **S0.** SSC pack voltage was reproduced from an independently written OCV model to ≤ 1.1 × 10⁻¹³ V. The author's ΔRTE was reproduced to ≤ 0.005 pp on 22 cases × 2 PySAM versions. A formula-free fine-step reference agreed within 0.06 pp.
- **G5.** All 61 campaign traces were reproduced byte for byte on the 22 recorded CSV columns and 10 compared catalog scalars (unrecorded SSC arrays such as `I_chargeable`/`P_chargeable` and runtime metadata excluded). DC attribution was checked by 64-point Gauss–Legendre integration and formula-free Richardson extrapolation (≤ 0.05 pp). AC scaling and every energy-only economic value were checked with separate review-agent code.
- **Evidence integrity (S0 R5).** 32 mutated evidence fixtures were evaluated in two modes each with 0 counterexamples. The fixtures included relabelled failures, rescaled physics and truncated populations. No incomplete population produced a passing result.

## What failed, and stays failed

| Stage | Criterion | Literal result | Meaning |
|---|---|---|---|
| S0 | G3-ORACLE | FAIL (4 steps in 3 cases; 0 cycles) | Step-level oracle tolerance missed on a handful of steps. Cycle-level attribution is unaffected. |
| S0 | G4-TEL | FAIL (13 of 220 uniform-step cases) | A uniform-step telescoping cross-check missed its 10⁻⁹ relative tolerance on 13 cases. |
| S0 | G4-CONV | SPECIFICATION CONFLICT | The frozen prose requires a five-point timestep grid, while the frozen case matrix runs three sweeps on three points. The conflict is recorded, not resolved in favour of a pass. |
| G5 | G5-ORACLE | FAIL (4 of 58,382 steps) | Near-zero steps fall below a 10⁻¹² kWh floor; the absolute errors are ≤ 2.2 × 10⁻¹⁴ kWh. |
| G5 | G5-FINE-REF | FAIL (3 of 6 OCV slopes) | Terminal-step clipping depresses the overall slope fit. Local 5 → 1 min slopes are 0.996–0.998, and Richardson extrapolation confirms the bias within 0.05 pp. |
| G5 | G5-TRAJ-MATCH | FAIL (1 of 18) | One control case misses the trajectory tolerance and is excluded from cross-run comparison. |

## Disclosures that travel with every claim

- **G5 pre-freeze probing.** Some schema and behaviour facts were observed in exploratory probes before the G5 freeze and written into the frozen records. The probes were not archived.
- **G5 post-execution finalisation.** The G5 evaluator was finalised after execution. Its regression snapshot has no independent weight; the independent weight rests on the reviewer's re-derivation.
- **S0 kernel isolation.** Kernel-level isolation of the S0 reproduction workspace could not be exercised on the review host. The launcher fails closed, and isolation remains *independently unverified*.
- **S0 coverage.** In fresh-mode reproduction, 20 cases per environment are incomplete and excluded from scientific coverage. They are SSC low-SOC power-limit stalls, preserved as failures.
