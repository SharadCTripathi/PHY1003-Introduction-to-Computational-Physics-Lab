# Lab 02: Classifying Data and Building 2D Plots

**Module:** 1 (CO2)  
**How to Run:** `python -m Module1_Basic_Data_Operations.Lab02_2D_Data_Visualization.lab02_starter`

In physics, plotting data without thinking about what kind of variable you measured often leads to misleading graphs. In this lab, we classify real sample data first and then choose the clearest 2D charts to tell the story.

## 1. Choosing the Right Variable Type and Chart

- **Qualitative (Categorical):**
  - *Nominal:* Labels with no natural ranking (like lab batch `A1`, `B1`) -> use bar or pie charts.
  - *Ordinal:* Labels with a clear order (like `Low`, `Medium`, `High`) -> use ordered bar charts.
- **Quantitative (Numerical):**
  - *Discrete:* Countable integers -> use bar/stem plots.
  - *Continuous:* Real-valued measurements (height, weight, time) -> use histograms for distributions and scatter/line plots for relationships.

## 2. Worked Example and Reference Plot

When you run `lab02_starter.py`, it loads [class_measurements.csv](../../data/class_measurements.csv) and draws a two-panel figure showing height vs. weight correlation alongside the weight distribution with mean and median lines:

![Lab 02 Reference Plot](../../assets/figures/lab02_example.png)

## 3. Your Coding Tasks in `lab02_starter.py`

1. `classify_columns()`: Label all six columns of `class_measurements.csv` by Type and Sub-type.
2. `plot_2d_dashboard(df)`: Build a 2x2 Matplotlib dashboard (scatter plot, histogram, bar chart, and pie chart).
3. `compute_histogram_bins(values, n_bins)`: Count histogram frequencies from scratch using a loop (without calling `np.histogram`).

## 4. Extra Practice Problems

1. **Solar Cycle Time Series:** Load `data/silso_sunspots_sample.csv` and plot monthly sunspot numbers vs. `decimal_year` to spot the ~11-year peaks.
2. **Global Temperature Anomalies:** Load `data/nasa_giss_temp_sample.csv` and plot `annual_anomaly_C`, `djf_anomaly_C`, and `jja_anomaly_C` on the same axes.
3. **Bin-Width Experiment:** Plot `height_cm` using 4, 8, and 15 histogram bins side by side and note how bin choice changes the visual shape.
