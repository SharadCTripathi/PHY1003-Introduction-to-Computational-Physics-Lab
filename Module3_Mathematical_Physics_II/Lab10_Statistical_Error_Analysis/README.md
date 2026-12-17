# Lab 10: Statistical Analysis and Measurement Error Propagation

**Module:** 3 (CO1, CO2, CO3)  
**Run:** `python -m Module3_Mathematical_Physics_II.Lab10_Statistical_Error_Analysis.lab10_starter`

## 1. Physics and Mathematical Background

Repeated laboratory measurements follow random variations quantified by:
- **Sample mean and sample standard deviation:** $\bar{x} = \frac{1}{N}\sum x_i$, $s = \sqrt{\frac{1}{N-1}\sum (x_i - \bar{x})^2}$.
- **Order statistics:** Median, lower quartile ($Q_1$), and upper quartile ($Q_3$) characterize skewed or outlier-affected datasets.
- **Error propagation:** If $Q = f(x)$, small uncertainties propagate as $\Delta Q \approx \left|\frac{df}{dx}\right|\Delta x$. For a circular rod of area $A = \frac{\pi}{4}d^2$, $\frac{\Delta A}{A} = 2\frac{\Delta d}{d}$.

## 2. Worked Demonstration and Reference Plot

The worked example analyzes student height measurements from [class_measurements.csv](../../data/class_measurements.csv), marking $\mu \pm \sigma$ and $\mu \pm 2\sigma$ intervals alongside a Gaussian PDF overlay.

![Lab 10 Reference Plot](../../assets/figures/lab10_example.png)

## 3. Coding Tasks in `lab10_starter.py`

1. `summary_statistics_scratch(values)`: Compute mean, median, $Q_1$, $Q_3$, and sample standard deviation using explicit sorting and loops.
2. `rod_area_relative_error(diameter_cm, rel_err_d, n_samples)`: Verify analytical vs. Monte Carlo relative error propagation for $A = \frac{\pi}{4} d^2$.
3. `find_outliers(values, z_thresh)`: Identify data points lying beyond $\mu \pm 2\sigma$.

## 4. Additional Practice Problems

1. **Mass Readings:** Compute the mean, sample standard deviation, and standard error of the mean ($\sigma / \sqrt{N}$) for $\{50.1, 50.2, 50.3, 50.1, 50.2\}\text{ g}$.
2. **Pendulum $g$ Uncertainty:** Using $g = \frac{4\pi^2 L}{T^2}$, simulate $10^4$ noisy measurements with $1\%$ uncertainty in $L$ and $0.5\%$ uncertainty in $T$, and verify $\frac{\Delta g}{g} \approx \sqrt{(\Delta L/L)^2 + (2\Delta T/T)^2}$.
3. **Quartile Boxplot:** Compare `height_cm` and `weight_kg` across lab batches using boxplots.
