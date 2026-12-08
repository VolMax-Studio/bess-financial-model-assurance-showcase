"""Minimal, dependency-light demonstrator of the endpoint-integration mechanism.

This is NOT a re-implementation of SSC and does not reproduce SSC's numbers.
It uses a synthetic open-circuit-voltage curve and zero internal resistance, so
the exact round-trip efficiency is 100 % by construction. Any shortfall is pure
numerical accounting error.

Native-style accounting  : energy of step k = I * V(q at END of step) * dt
Reference accounting     : energy of step k = integral of V(q) dq over the step

Checks performed:
  1. constant OCV  -> endpoint and reference agree exactly (negative control);
  2. linear OCV    -> endpoint error equals 0.5 * slope * sum(dq^2) (closed form);
  3. curved OCV    -> RTE error shrinks proportionally to the timestep (first order).

Requires: numpy. Exit code 1 if a check fails.
"""
import sys

import numpy as np

Q_AH = 100.0                 # cell capacity, Ah (synthetic)
SOC_LO, SOC_HI = 0.10, 0.90  # 10-90 % window
C_RATE = 0.5


def ocv_toy(q):
    """Synthetic curve with a rising slope and an exponential top knee (volts)."""
    s = q / Q_AH
    return 3.30 + 0.45 * s + 0.08 * np.exp(12.0 * (s - 0.92))


def ocv_toy_integral(q0, q1):
    def F(q):
        s = q / Q_AH
        return Q_AH * (3.30 * s + 0.225 * s**2 + (0.08 / 12.0) * np.exp(12.0 * (s - 0.92)))
    return F(q1) - F(q0)


def ocv_linear(q, v0=3.2, m=0.004):
    return v0 + m * q


def cycle(ocv, ocv_int, dt_min):
    """Charge then discharge at constant current; return (rte_endpoint, rte_reference, sum_dq2)."""
    i_a = C_RATE * Q_AH
    dq_full = i_a * dt_min / 60.0
    qa, qb = SOC_LO * Q_AH, SOC_HI * Q_AH
    edges = np.arange(qa, qb, dq_full)
    edges = np.append(edges, qb)          # last step clipped, as a real grid would be
    q0, q1 = edges[:-1], edges[1:]
    dq = q1 - q0
    e_chg_end = np.sum(ocv(q1) * dq)                   # charging: voltage at end of step
    e_dis_end = np.sum(ocv(q0) * dq)                   # discharging q1 -> q0: end is q0
    e_ref = np.sum(ocv_int(q0, q1))
    return 100.0 * e_dis_end / e_chg_end, 100.0 * e_ref / e_ref, float(np.sum(dq**2))


def main():
    fails = []

    # 1. Negative control: constant OCV.
    const = lambda q: np.full_like(np.asarray(q, float), 3.2)
    const_int = lambda a, b: 3.2 * (b - a)
    r_end, r_ref, _ = cycle(const, const_int, 60)
    ok = abs(r_end - r_ref) < 1e-12
    print(f"{'OK  ' if ok else 'FAIL'} constant OCV, 60 min: endpoint RTE {r_end:.12f} % vs reference {r_ref:.12f} %")
    fails += [] if ok else ["constant control"]

    # 2. Linear OCV closed form.
    m = 0.004
    lin_int = lambda a, b: 3.2 * (b - a) + 0.5 * m * (b**2 - a**2)
    for dt in (60, 15):
        i_a = C_RATE * Q_AH
        edges = np.append(np.arange(SOC_LO * Q_AH, SOC_HI * Q_AH, i_a * dt / 60), SOC_HI * Q_AH)
        q0, q1 = edges[:-1], edges[1:]
        err_chg = np.sum(ocv_linear(q1) * (q1 - q0)) - np.sum(lin_int(q0, q1))
        closed = 0.5 * m * np.sum((q1 - q0) ** 2)
        ok = abs(err_chg - closed) <= 1e-9 * max(1.0, abs(closed))
        print(f"{'OK  ' if ok else 'FAIL'} linear OCV, {dt:2d} min: charge-energy error {err_chg:.9f} Wh "
              f"vs closed form 0.5*m*sum(dq^2) = {closed:.9f}")
        fails += [] if ok else [f"linear {dt}"]

    # 3. Curved OCV: first-order convergence.
    print("\nSynthetic curved OCV, R = 0 (exact RTE = 100 %), 0.5C, 10-90 % SOC")
    print(f"{'dt [min]':>8s} {'endpoint RTE [%]':>17s} {'error [pp]':>11s}")
    errs = []
    dts = (60, 30, 15, 5, 1)
    for dt in dts:
        r_end, r_ref, _ = cycle(ocv_toy, ocv_toy_integral, dt)
        errs.append(r_end - r_ref)
        print(f"{dt:8d} {r_end:17.4f} {r_end - r_ref:11.4f}")
    slope = np.polyfit(np.log(dts), np.log(np.abs(errs)), 1)[0]
    ok = 0.9 < slope < 1.1 and all(e < 0 for e in errs)
    print(f"{'OK  ' if ok else 'FAIL'} log-log slope of |error| vs dt = {slope:.3f} (first order expected)")
    fails += [] if ok else ["convergence"]

    if fails:
        print("FAILED:", ", ".join(fails))
        return 1
    print("\nDEMONSTRATOR CHECKS PASSED (illustrative mechanism only; not SSC output)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
