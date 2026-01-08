import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm

# =========================
# Configuration
# =========================
CSV_PATH = "data/response_times.csv"
COLUMN_NAME = "response_ms"
SLA_THRESHOLD = 200  # milliseconds
CONFIDENCE_LEVEL = 0.95
RANDOM_SEED = 42

# =========================
# Load Data
# =========================
data = pd.read_csv(CSV_PATH)
response_times = data[COLUMN_NAME].dropna()
response_times = response_times[response_times >= 0]

n = len(response_times)

# =========================
# Distribution Fitting
# =========================
mu = response_times.mean()
sigma = response_times.std(ddof=0)  # MLE estimator

print(f"Sample size (n): {n}")
print(f"Estimated mean (μ): {mu:.2f} ms")
print(f"Estimated std deviation (σ): {sigma:.2f} ms")

# =========================
# Probability Calculation
# =========================
z = (SLA_THRESHOLD - mu) / sigma
sla_violation_prob = 1 - norm.cdf(z)

print(f"P(X > {SLA_THRESHOLD} ms) = {sla_violation_prob:.4f}")

# =========================
# Confidence Interval
# =========================
z_critical = norm.ppf(1 - (1 - CONFIDENCE_LEVEL) / 2)
ci_lower = mu - z_critical * sigma / np.sqrt(n)
ci_upper = mu + z_critical * sigma / np.sqrt(n)

print(f"{int(CONFIDENCE_LEVEL*100)}% CI for mean: "
      f"[{ci_lower:.2f}, {ci_upper:.2f}] ms")

# =========================
# Simulation
# =========================
np.random.seed(RANDOM_SEED)
simulated_data = np.random.normal(mu, sigma, n)

# =========================
# Visualization
# =========================

# Figure B.1 – Histogram + fitted curve
plt.figure()
plt.hist(response_times, bins=30, density=True, alpha=0.6)
x = np.linspace(response_times.min(), response_times.max(), 500)
plt.plot(x, norm.pdf(x, mu, sigma))
plt.axvline(SLA_THRESHOLD)
plt.title("Histogram of Response Times with Fitted Normal Distribution")
plt.xlabel("Response Time (ms)")
plt.ylabel("Density")
plt.savefig("plots/histogram_fit.png")
plt.close()

# Figure B.2 – SLA Tail Probability
plt.figure()
plt.hist(response_times, bins=30, density=True, alpha=0.6)
plt.plot(x, norm.pdf(x, mu, sigma))
plt.axvline(SLA_THRESHOLD)
plt.fill_between(
    x,
    norm.pdf(x, mu, sigma),
    where=(x >= SLA_THRESHOLD),
    alpha=0.4
)
plt.title("SLA Exceedance (Tail Probability)")
plt.xlabel("Response Time (ms)")
plt.ylabel("Density")
plt.savefig("plots/sla_tail.png")
plt.close()

# Figure B.3 – Confidence Interval
plt.figure()
plt.errorbar(mu, 1, xerr=[[mu - ci_lower], [ci_upper - mu]], fmt='o')
plt.yticks([])
plt.title("Confidence Interval for Mean Response Time")
plt.xlabel("Response Time (ms)")
plt.savefig("plots/confidence_interval.png")
plt.close()

print("Plots saved in /plots directory.")
