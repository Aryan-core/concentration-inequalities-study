import numpy as np

# ----------------------------
# Parameters
# ----------------------------
n = 200
p = 0.1
delta = 0.3
trials = 200000

# ----------------------------
# Simulate Binomial samples
# ----------------------------
samples = np.random.binomial(n, p, size=trials)

threshold = int((1 + delta) * n * p)

# Empirical tail probability
empirical_prob = np.mean(samples >= threshold)

# ----------------------------
# Chebyshev bound
# ----------------------------
var = n * p * (1 - p)
epsilon = delta * n * p
chebyshev_bound = var / (epsilon ** 2)

# ----------------------------
# KL divergence
# ----------------------------
q = (1 + delta) * p
D = q * np.log(q / p) + (1 - q) * np.log((1 - q) / (1 - p))

chernoff_bound = np.exp(-n * D)

# ----------------------------
# Print results
# ----------------------------
print("Parameters:")
print(f"n = {n}, p = {p}, delta = {delta}")
print()

print("Results:")
print(f"Empirical tail probability: {empirical_prob:.6e}")
print(f"Chebyshev bound:            {chebyshev_bound:.6e}")
print(f"Chernoff (KL) bound:        {chernoff_bound:.6e}")
