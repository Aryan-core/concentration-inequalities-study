Concentration Inequalities and Tail Behavior in Erdős–Rényi Random Graphs

**Author:** Aryan Khan  
Undergraduate Probability Theory Study Project

---

## Overview

This project studies classical concentration inequalities and their asymptotic behavior, with applications to degree distributions in Erdős–Rényi random graphs $begin:math:text$ G(n,p) $end:math:text$.

We compare:

- Markov inequality  
- Chebyshev inequality  
- Chernoff (Cramér) bounds  

with emphasis on **polynomial vs exponential decay regimes**.

The project combines:

- Rigorous theorem–proof derivations  
- Large deviation interpretation  
- KL divergence analysis  
- Random graph applications  
- Numerical simulation for validation  

---

## Project Structure

```
concentration-inequalities-study/
│
├── report.pdf        # Full mathematical write-up
├── report.tex        # LaTeX source code
├── simulation.py     # Numerical validation
└── README.md
```

---

## 1. Classical Concentration Inequalities

### Markov Inequality

```
P(X ≥ a) ≤ E[X] / a
```

Derived from first principles using indicator functions.

---

### Chebyshev Inequality

```
P(|X - E[X]| ≥ t) ≤ Var(X) / t^2
```

Obtained via the second-moment method.

This yields **polynomial decay** for linear deviations.

---

### Chernoff Bound (MGF Method)

```
P(S_n ≥ nq) ≤ exp(-n I(q))
```

where the rate function arises from an exponential tilting argument.

This yields **exponential decay**.

---

## 2. Legendre Transform and KL Divergence

The Chernoff exponent is obtained by solving the optimization problem:

```
sup_λ { λ q − log E[e^{λX}] }
```

This Legendre transform yields the Bernoulli KL divergence:

```
D(q || p) = q log(q/p) + (1 − q) log((1 − q)/(1 − p))
```

---

### Small-Deviation Expansion

For q = p(1 + δ) and small δ:

```
D(p(1+δ) || p) = (p δ^2) / (2(1 − p)) + O(δ^3)
```

This explains why Chernoff behaves like:

```
exp(−c n δ^2)
```

in the moderate deviation regime.

---

## 3. Applications to Random Graphs

For an Erdős–Rényi graph $begin:math:text$ G(n,p) $end:math:text$:

- Degree distribution:

```
deg(v) ~ Bin(n−1, p)
```

- Maximum degree via union bound:

```
P(Δ(G) ≥ (1+δ)np) ≤ n exp(−c n)
```

This shows that polynomial prefactors do not destroy exponential decay.

We explicitly compare:

- Chebyshev (polynomial decay)
- Chernoff (exponential decay)
- Empirical simulation

---

## 4. Large Deviation Interpretation

Chernoff bounds are interpreted through large deviation theory:

```
P(S_n / n ≈ q) ≈ exp(−n D(q || p))
```

This identifies KL divergence as the natural **rate function** governing rare events.

---

## Simulation

The file `simulation.py` performs:

- Empirical estimation of binomial tail probabilities  
- Comparison with Chebyshev and Chernoff bounds  
- Standard error computation  
- Optional semilog visualization  

Install dependencies:

```
pip install numpy matplotlib scipy
```

Run:

```
python simulation.py
```

---

## References

- Alon & Spencer — *The Probabilistic Method*  
- Boucheron, Lugosi, Massart — *Concentration Inequalities*  
- Janson, Łuczak, Ruciński — *Random Graphs*  
- Cover & Thomas — *Elements of Information Theory*

---

## Author

Aryan Khan  
Drexel University
