# Concentration Inequalities and Tail Behavior in Erdős–Rényi Random Graphs

Author: Aryan Khan  
Undergraduate Study Project – Probability Theory  

---

## Overview

This project studies concentration inequalities and their asymptotic behavior, with applications to degree distributions in Erdős–Rényi random graphs \( G(n,p) \).

The goal is to compare:

- Markov inequality  
- Chebyshev inequality  
- Chernoff (Cramér) bounds  

and understand their **polynomial vs exponential decay regimes**.

The project combines:

- Rigorous theorem–proof derivations  
- Large deviation interpretation  
- KL divergence analysis  
- Random graph applications  
- Numerical simulation for validation  

---

## Main Mathematical Contributions

### 1. Classical Inequalities (Formal Derivations)
- Markov inequality (proof from first principles)
- Chebyshev inequality via second-moment method
- Chernoff bound via mgf technique

---

### 2. Legendre Transform & KL Divergence

The Chernoff exponent is derived by solving:

\[
\sup_{\lambda} \left( \lambda q - \log \mathbb{E}[e^{\lambda X}] \right)
\]

This optimization yields the Bernoulli KL divergence:

\[
D(q\|p)
= q\log\frac{q}{p}
+ (1-q)\log\frac{1-q}{1-p}
\]

We also compute the small-deviation expansion:

\[
D(p(1+\delta)\|p)
= \frac{p\delta^2}{2(1-p)} + O(\delta^3)
\]

This explains why Chernoff behaves like:

\[
\exp(-c n \delta^2)
\]

for moderate deviations.

---

### 3. Random Graph Applications

For \( G(n,p) \):

- Degree distribution: \( \deg(v) \sim \text{Bin}(n-1,p) \)
- Exponential control of maximum degree via union bound
- Comparison of polynomial vs exponential decay

We show:

\[
\mathbb{P}(\Delta(G) \ge (1+\delta)np)
\le n \exp(-c n)
\]

---

### 4. Large Deviation Perspective

The Chernoff bound is interpreted as a large deviation principle:

\[
\mathbb{P}\left(\frac{S_n}{n} \approx q\right)
\approx \exp(-n D(q\|p))
\]

This identifies KL divergence as the natural rate function.

---

## Simulation

The file `simulation.py` performs:

- Empirical estimation of binomial tail probabilities
- Comparison with Chebyshev and Chernoff bounds
- Standard error computation
- Optional semilog visualization

To run:

```bash
pip install numpy matplotlib scipy
python simulation.py
