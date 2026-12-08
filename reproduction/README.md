# Minimal public demonstrator

Two scripts, numpy only, running in seconds. Neither re-runs SSC.

| Script | What it shows | Pass condition |
|---|---|---|
| `endpoint_integration_demo.py` | The endpoint-integration mechanism on a synthetic voltage curve with R = 0 (exact RTE = 100 %) | Constant-OCV control has zero error. Linear-OCV error equals the closed form ½ m Σ Δq². Curved-OCV error converges at first order in Δt. |
| `break_even_from_rte.py` | Recomputes the published G5 energy-only economics from the published break-even ratios | Every headline value (AC shortfall, ratio inflation, premium inflation, the +0.55 € / −0.81 € example) matches within rounding |

```bash
pip install -r ../requirements.txt
python endpoint_integration_demo.py
python break_even_from_rte.py
```

Both scripts exit with status 1 on any mismatch.

The synthetic curve in `endpoint_integration_demo.py` is not a SAM preset. Its numbers illustrate the mechanism and are not comparable to the SSC results in the technical report.
