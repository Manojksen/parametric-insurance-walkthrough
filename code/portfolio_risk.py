"""Portfolio loss simulation behind the last two charts of the walkthrough.

All payouts are illustrative ($ million, five example covers, 2000-2024).

Method
  1. Resample whole historical years, so covers that paid together stay together.
  2. Scale each cover's payout by lognormal noise (mean 1, sigma 0.25).
  3. Read expected loss, VaR and TVaR from the simulated annual totals.
  4. Technical premium = expected loss + 15% cost of capital on (TVaR99 - expected loss).

Run: python portfolio_risk.py
"""
from pathlib import Path

import numpy as np

YEARS, SIGMA, COST_OF_CAPITAL, SEED = 200_000, 0.25, 0.15, 7


def load():
    path = Path(__file__).with_name("example_payouts.csv")
    return np.genfromtxt(path, delimiter=",", skip_header=1)[:, 1:]


def simulate(hist, years=YEARS, sigma=SIGMA, seed=SEED):
    rng = np.random.default_rng(seed)
    base = hist[rng.integers(0, len(hist), years)]
    noise = np.exp(sigma * rng.standard_normal(base.shape) - sigma**2 / 2)
    return base * noise


def summary(hist, losses):
    total = losses.sum(axis=1)
    var99, var996 = np.quantile(total, [0.99, 0.996])
    tvar99 = total[total >= var99].mean()
    mean = total.mean()
    premium = mean + COST_OF_CAPITAL * (tvar99 - mean)
    return {
        "expected annual loss": mean,
        "1-in-100 (VaR 99%)": var99,
        "1-in-250 (VaR 99.6%)": var996,
        "TVaR 99%": tvar99,
        "technical premium": premium,
        "expected loss ratio": mean / premium,
        "history: worst years added up": hist.max(axis=0).sum(),
        "history: worst portfolio year": hist.sum(axis=1).max(),
    }


if __name__ == "__main__":
    history = load()
    for name, value in summary(history, simulate(history)).items():
        print(f"{name:32s} {value:6.2f}")
