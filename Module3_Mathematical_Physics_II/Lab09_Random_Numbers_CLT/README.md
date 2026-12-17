# Lab 09: Random Numbers, Binomial Distribution, and the Central Limit Theorem

**Module:** 3 (CO1, CO2, CO3)  
**Run:** `python -m Module3_Mathematical_Physics_II.Lab09_Random_Numbers_CLT.lab09_starter`

## 1. Physics and Mathematical Background

Randomness appears in radioactive decay, thermal fluctuations, Brownian motion, and Monte Carlo integration.
- **Linear Congruential Generator (LCG):** Generates deterministic pseudo-random integers via $X_{n+1} = (a X_n + c) \bmod m$.
- **Binomial Distribution:** Probability of $k$ successes in $n$ independent trials with probability $p$:
  $$P(k) = \binom{n}{k} p^k (1 - p)^{n-k}$$
- **Central Limit Theorem (CLT):** Sample means of $n$ independent draws from any finite-variance distribution approach a Gaussian $\mathcal{N}(\mu, \sigma / \sqrt{n})$ as $n$ grows.

## 2. Worked Demonstration and Reference Plot

The worked example estimates $\pi$ by Monte Carlo sampling (showing $1/\sqrt{N}$ convergence) alongside the Binomial probability distribution for $n = 12$ fair coin tosses.

![Lab 09 Reference Plot](../../assets/figures/lab09_example.png)

## 3. Coding Tasks in `lab09_starter.py`

1. `lcg_uniform(seed, count)`: Generate `count` pseudo-random numbers in $[0, 1)$.
2. `binomial_pmf(n, k, p)`: Compute exact Binomial probabilities.
3. `central_limit_demo(sample_size, n_experiments, rng)`: Verify the CLT numerically from a Uniform $[0, 1]$ population.

## 4. Additional Practice Problems

1. **Multi-Coin Toss Probability:** For 12 fair coin tosses, compute $P(4 \le H \le 7)$ using both the Binomial sum and the Normal approximation $\mathcal{N}(np, \sqrt{np(1-p)})$.
2. **1D Random Walk:** Simulate 500 random walkers taking $N = 1000$ unit steps ($\pm 1$) and verify that mean-squared displacement scales linearly as $\langle x^2 \rangle = N$.
3. **Monte Carlo Integral:** Estimate $\int_0^1 e^{-x^2}\,dx$ using $10^4$ uniform random points and report the standard error.
