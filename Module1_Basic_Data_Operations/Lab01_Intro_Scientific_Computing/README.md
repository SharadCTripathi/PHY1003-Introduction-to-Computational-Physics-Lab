# Lab 01: Getting Started with Scientific Computing and Approximation Errors

**Module:** 1 (CO2)  
**How to Run:** `python -m Module1_Basic_Data_Operations.Lab01_Intro_Scientific_Computing.lab01_starter`

Welcome to your first lab! Today we will practice writing clean Python loops and functions from scratch, and see first-hand why computers do not give "infinite precision" answers.

## 1. What You Need to Know

Whenever we evaluate a smooth function like $\sin(x)$ or $\cos(x)$ on a computer, two kinds of error show up:

- **Truncation error** happens when we stop an infinite Maclaurin series after $n$ terms:
  $$\sin(x) = \sum_{k=0}^{n-1} \frac{(-1)^k x^{2k+1}}{(2k+1)!}, \qquad \cos(x) = \sum_{k=0}^{n-1} \frac{(-1)^k x^{2k}}{(2k)!}$$
- **Rounding error** happens because computers store real numbers using a finite number of digits.

We measure both using **absolute error** $E_{\text{abs}} = |y_{\text{exact}} - y_{\text{approx}}|$ and **percentage error** $E_{\%} = \frac{E_{\text{abs}}}{|y_{\text{exact}}|} \times 100\%$.

## 2. How to Structure the Loop

1. Start an accumulator `total = 0.0`.
2. Loop over term index `k = 0, 1, ..., n - 1`.
3. Add each term to `total` (or update the next term directly from the previous term so factorials never grow huge).
4. Compare your estimate against Python's `math.sin(x)` or `math.cos(x)`.

## 3. Look at the Worked Example First

Open `lab01_starter.py` and run it in Anaconda Prompt. The worked example compares 3-decimal truncation vs. rounding error on `0.00545828`, builds a geometric progression, and plots how quickly Taylor errors shrink as you add terms:

![Lab 01 Reference Plot](../../assets/figures/lab01_example.png)

## 4. Your Coding Tasks in `lab01_starter.py`

Once you see how the worked example runs, complete these three functions:
1. `fibonacci_sequence(n)`: Return the first `n` Fibonacci numbers using a `for` loop.
2. `taylor_sin_table(x, max_terms)`: Return `(n_terms, approx, abs_error, pct_error)` for $\sin(x)$ across `1..max_terms`.
3. `taylor_cos_fast(x, tol)`: Compute $\cos(x)$ using the recurrence $t_k = -t_{k-1} \frac{x^2}{(2k-1)(2k)}$ until $|t_k| < \text{tol}$.

## 5. Extra Practice Problems

Try these on your own once the starter checks pass:
1. **Permutation Calculator:** Write `permutation_npr(n, r)` using an `if` check ($0 \le r \le n$) and a loop-based factorial helper, and test it on $P(8, 3)$ and $P(10, 4)$.
2. **Cosine Error Table:** Evaluate $\cos(\pi/3)$ using $n = 2, 3, 4, 5$ Taylor terms and print a clean table of value, absolute error, and percentage error.
3. **Alternating Harmonic Series:** Sum $\sum_{k=1}^{N} \frac{(-1)^{k+1}}{k}$ for $N = 10, 100, 1000$ and plot its convergence toward $\ln(2)$.
4. **Cancellation Trap:** Compare $(1 - \cos x) / x^2$ against $2\sin^2(x/2) / x^2$ for $x = 10^{-1}, 10^{-3}, \dots, 10^{-8}$ and notice where subtraction loses digits.
