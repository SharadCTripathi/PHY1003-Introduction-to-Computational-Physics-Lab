# Lab 09: Random Numbers, Binomial Trials, and the Central Limit Theorem

**Module:** 3 (CO1, CO2, CO3)  
**How to Run:** `python -m Module3_Mathematical_Physics_II.Lab09_Random_Numbers_CLT.lab09_starter`

From radioactive decay to thermal noise and Monte Carlo simulations, randomness is a central tool in computational physics. Today we see how computers generate pseudo-random numbers, check coin-toss probabilities, and watch the Central Limit Theorem emerge before our eyes.

## 1. Key Formulas

- **Linear Congruential Generator (LCG):** Produces pseudo-random integers using $X_{n+1} = (a X_n + c) \bmod m$, then scales by $m$ to lie in $[0, 1)$.
- **Binomial Distribution:** Probability of getting $k$ successes in $n$ independent trials of probability $p$:
  $$P(k) = \binom{n}{k} p^k (1 - p)^{n-k}$$
- **Central Limit Theorem (CLT):** Take $n$ independent draws from *any* distribution with mean $\mu$ and standard deviation $\sigma$. The distribution of sample averages approaches a bell-shaped Gaussian $\mathcal{N}(\mu, \sigma/\sqrt{n})$ as $n$ grows.

## 2. Worked Example and Reference Plot

Run `lab09_starter.py` to estimate $\pi$ by throwing random darts inside a unit square (watching the error shrink like $1/\sqrt{N}$) alongside the Binomial distribution for $n = 12$ coin tosses:

![Lab 09 Reference Plot](../../assets/figures/lab09_example.png)

## 3. Your Coding Tasks in `lab09_starter.py`

1. `lcg_uniform(seed, count)`: Generate `count` numbers in $[0, 1)$ using the LCG recurrence.
2. `binomial_pmf(n, k, p)`: Compute exact Binomial probabilities.
3. `central_limit_demo(sample_size, n_experiments, rng)`: Draw repeated averages from Uniform $[0, 1]$ and verify the CLT mean and spread.

## 4. Extra Practice Problems

1. **Coin-Toss Window:** For 12 fair tosses, calculate $P(4 \le H \le 7)$ using the Binomial sum and compare it with the Normal approximation.
2. **1D Random Walk:** Simulate 500 walkers taking $N = 1000$ random steps ($\pm 1$) and check that $\langle x^2 \rangle \approx N$.
3. **Monte Carlo Integral:** Estimate $\int_0^1 e^{-x^2}\,dx$ using $10^4$ uniform random points and print the standard error.
