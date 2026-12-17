# Lab 01: Introduction to Scientific Computing and Error Analysis

**Module:** 1 (CO2)  
**Run:** `python -m Module1_Basic_Data_Operations.Lab01_Intro_Scientific_Computing.lab01_starter`

## 1. Physics and Mathematical Background

Scientific computation requires representing continuous functions with finite series and finite-precision arithmetic. Two fundamental error sources arise in every numerical calculation:

- **Truncation error:** Error introduced by stopping an infinite series after $n$ terms, such as the Maclaurin expansions:
  $$\sin(x) = \sum_{k=0}^{n-1} \frac{(-1)^k x^{2k+1}}{(2k+1)!}, \qquad \cos(x) = \sum_{k=0}^{n-1} \frac{(-1)^k x^{2k}}{(2k)!}$$
- **Rounding error:** Error caused by representing real numbers with a finite number of decimal or binary digits.
- **Error definitions:** $E_{\text{abs}} = |y_{\text{exact}} - y_{\text{approx}}|$ and $E_{\%} = \frac{E_{\text{abs}}}{|y_{\text{exact}}|} \times 100\%$.

## 2. Algorithm Overview

1. Initialize an accumulator `total = 0.0` and sign factor `(-1)^k`.
2. Loop over term index `k = 0, 1, ..., n - 1`.
3. Add each term to `total` (or update the next term recursively from the previous term to avoid large factorials).
4. Compare `total` against `math.sin(x)` or `math.cos(x)` to tabulate absolute and percentage errors.

## 3. Worked Demonstration and Reference Plot

Running `lab01_starter.py` executes a complete worked demonstration that compares truncation error vs. rounding error on `0.00545828`, generates a geometric progression, and plots the exponential drop in truncation error for $\sin(x)$ and $\cos(x)$ as $n$ increases.

![Lab 01 Reference Plot](../../assets/figures/lab01_example.png)

## 4. Coding Tasks in `lab01_starter.py`

1. `fibonacci_sequence(n)`: Return the first `n` Fibonacci numbers using a `for` loop.
2. `taylor_sin_table(x, max_terms)`: Compute `(n_terms, approx, abs_error, pct_error)` for $\sin(x)$ across `1..max_terms`.
3. `taylor_cos_fast(x, tol)`: Compute $\cos(x)$ via term recurrence $t_k = -t_{k-1} \frac{x^2}{(2k-1)(2k)}$ until $|t_k| < \text{tol}$.

## 5. Additional Practice Problems

1. **Permutation Calculator:** Write a function `permutation_npr(n, r)` using `if` validation ($0 \le r \le n$) and a loop-based factorial function, and test it on $P(8, 3)$ and $P(10, 4)$.
2. **Cosine Error Table:** Evaluate $\cos(\pi/3)$ using $n = 2, 3, 4, 5$ Taylor terms and print a clean table of estimated value, absolute error, and percentage error.
3. **Harmonic and Alternating Series:** Compute the partial sums of $\sum_{k=1}^{N} \frac{(-1)^{k+1}}{k}$ for $N = 10, 100, 1000$ and plot its convergence toward $\ln(2)$.
4. **Catastrophic Cancellation:** Compare $(1 - \cos x) / x^2$ vs. $2\sin^2(x/2) / x^2$ for $x = 10^{-1}, 10^{-3}, \dots, 10^{-8}$ and observe where floating-point subtraction loses accuracy.
