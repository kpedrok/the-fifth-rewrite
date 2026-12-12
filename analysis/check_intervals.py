"""Cross-check exact tests and Bonferroni intervals against SciPy."""

import json
from pathlib import Path

import numpy as np
from scipy.stats import beta, hypergeom

r = json.loads(
    (Path(__file__).resolve().parents[1] / "experiments/sentence-swap/summary.json").read_text()
)


def cp(n):
    """Clopper–Pearson interval for one of four strata, n successes in 25 calls."""
    t = 0.00625
    return (
        0 if n == 0 else beta.ppf(t, n, 26 - n),
        1 if n == 25 else beta.ppf(1 - t, n + 1, 25 - n),
    )


for model, data in r["reader_counts_and_contrasts"].items():
    for person, blocks in data.items():
        for g in (4, 5, 0):
            d1 = blocks["g%d" % (g or 4)]["counts_by_order"]["unconditional"]
            d2 = blocks["g%d" % (g or 5)]["counts_by_order"]["conditional"]
            sums, lo, hi, obs = [1], 0, 0, 0
            for key in ["AB", "BA"]:
                a, b = d1[key]["help"], d2[key]["help"]
                x, y = cp(a)
                l, h = cp(b)
                lo += 50 * (x - h)
                hi += 50 * (y - l)
                sums = np.convolve(sums, hypergeom.pmf(np.arange(26), 50, a + b, 25))
                obs += a
            test = blocks["g%d" % g]["clause_effect"] if g else blocks["intact_4_minus_5"]
            assert np.isclose(sum(sums[obs:]), test["p_greater"], rtol=1e-10, atol=0)
            assert np.allclose([lo, hi], test["interval_95_pp"], atol=0.000051, rtol=0)
print("All 12 exact p-values and 95% intervals checked independently")
