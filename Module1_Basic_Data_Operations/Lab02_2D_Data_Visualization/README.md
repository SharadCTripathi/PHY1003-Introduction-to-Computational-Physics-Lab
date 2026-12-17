# Lab 02: Data Taxonomy and Two-Dimensional Visualization

**Module:** 1 (CO2)  
**Run:** `python -m Module1_Basic_Data_Operations.Lab02_2D_Data_Visualization.lab02_starter`

## 1. Physics and Data Analysis Background

Before plotting experimental or observational records, variables must be classified correctly:

- **Qualitative (Categorical):** Nominal (labels without order, e.g., lab batch `A1`, `B1`) and Ordinal (ordered labels, e.g., `Low`, `Medium`, `High`).
- **Quantitative (Numerical):** Discrete (integer counts) and Continuous (measured real quantities such as height, weight, or period).

Choosing the right plot depends on the variable type: scatter plots reveal correlations between two continuous quantities, histograms display frequency distributions of continuous measurements, and bar or pie charts summarize categorical counts.

## 2. Worked Demonstration and Reference Plot

The worked example loads [class_measurements.csv](../../data/class_measurements.csv) and produces a two-panel figure showing height vs. weight correlation and the weight distribution with mean and median markers.

![Lab 02 Reference Plot](../../assets/figures/lab02_example.png)

## 3. Coding Tasks in `lab02_starter.py`

1. `classify_columns()`: Classify all six columns of `class_measurements.csv` by Type and Sub-type.
2. `plot_2d_dashboard(df)`: Build a 2x2 Matplotlib dashboard (scatter, histogram, bar chart, pie chart).
3. `compute_histogram_bins(values, n_bins)`: Compute histogram bin edges and frequency counts from scratch using loops.

## 4. Additional Practice Problems

1. **Solar Time Series:** Load `data/silso_sunspots_sample.csv` and plot monthly sunspot counts against `decimal_year`, highlighting the 11-year solar cycle peaks.
2. **Temperature Anomalies:** Load `data/nasa_giss_temp_sample.csv` and create a comparative line plot of `annual_anomaly_C`, `djf_anomaly_C`, and `jja_anomaly_C`.
3. **Histogram Bin Sensitivity:** Plot the height distribution from `class_measurements.csv` using 4, 8, and 15 bins side by side and comment on under-binning vs. over-binning.
