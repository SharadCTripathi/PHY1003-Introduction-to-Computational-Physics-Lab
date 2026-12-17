# Lab 10: Statistical Analysis and Error Propagation

**Module:** 3 (CO1, CO2, CO3)  
**How to Run:** `python -m Module3_Mathematical_Physics_II.Lab10_Statistical_Error_Analysis.lab10_starter`

Whenever you repeat an experiment in the physics lab, small random fluctuations spread out your readings. Today we compute descriptive statistics from scratch and see how measurement uncertainty in one quantity propagates into calculated results.

## 1. Key Ideas

- **Center and Spread:** Sample mean $\bar{x} = \frac{1}{N}\sum x_i$ and sample standard deviation $s = \sqrt{\frac{1}{N-1}\sum (x_i - \bar{x})^2}$.
- **Quartiles:** After sorting your data, the median, lower quartile ($Q_1$), and upper quartile ($Q_3$) describe the middle and spread without being thrown off by extreme outliers.
- **Error Propagation:** If $A = \frac{\pi}{4} d^2$, a fractional uncertainty $\frac{\Delta d}{d}$ doubles in the area: $\frac{\Delta A}{A} = 2\frac{\Delta d}{d}$.

## 2. Worked Example and Reference Plot

Run `lab10_starter.py` to analyze height measurements from [class_measurements.csv](../../data/class_measurements.csv), plotting the histogram together with its mean, $\pm 1\sigma$ band, and fitted Gaussian curve:

![Lab 10 Reference Plot](../../assets/figures/lab10_example.png)

## 3. Your Coding Tasks in `lab10_starter.py`

1. `summary_statistics_scratch(values)`: Compute mean, median, $Q_1$, $Q_3$, and sample standard deviation using sorting and loops (without calling NumPy stats).
2. `rod_area_relative_error(diameter_cm, rel_err_d, n_samples)`: Compare analytical vs. Monte Carlo relative error in cross-sectional area.
3. `find_outliers(values, z_thresh)`: Flag measurements outside $\mu \pm 2\sigma$.

## 4. Extra Practice Problems

1. **Repeated Mass Readings:** Calculate mean, sample standard deviation, and standard error ($\sigma / \sqrt{N}$) for $\{50.1, 50.2, 50.3, 50.1, 50.2\}\text{ g}$.
2. **Pendulum $g$ Uncertainty:** Using $g = \frac{4\pi^2 L}{T^2}$, simulate $10^4$ measurements with $1\%$ error in $L$ and $0.5\%$ error in $T$, and check the propagated error in $g$.
3. **Batch Comparison:** Draw side-by-side boxplots of `height_cm` and `weight_kg` across the four student batches.
