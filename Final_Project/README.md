# Final Project - Computational Physics

The final project is an integrative computational investigation in which groups of **2 to 3 students** apply concepts from **Basic Data Operations**, **Mathematical Physics**, and **Particle Dynamics** to model, simulate, visualize, and interpret a physical system in Python.

---

## Approved Computational Investigation Projects

Select **one project** and complete **all associated problems**.

### Project 1: Analysis of Solar Activity Data
- **Related Module:** Module 1 - Basic Data Operations
- **Dataset:** Bundled sample [silso_sunspots_sample.csv](../data/silso_sunspots_sample.csv) (or full WDC-SILSO archive at https://www.sidc.be/silso/datafiles)
- **Problems:**
  1. Import the monthly sunspot dataset and generate a multi-decade time-series plot of solar activity.
  2. Compute moving averages (e.g., 13-month smoothed series) and estimate solar cycle periodicity via spectral or autocorrelation analysis.
  3. Compare yearly and monthly averages and identify solar maximum and minimum epochs.

### Project 2: Global Temperature Data Visualization
- **Related Module:** Module 1 - Basic Data Operations
- **Dataset:** Bundled sample [nasa_giss_temp_sample.csv](../data/nasa_giss_temp_sample.csv) (or NASA GISS archive at https://data.giss.nasa.gov/gistemp/)
- **Problems:**
  1. Plot long-term global temperature anomalies alongside 5-year and 10-year moving averages.
  2. Build heatmaps or 2D surface visualizations comparing seasonal (`DJF`, `JJA`) and annual anomalies across decades.
  3. Perform linear and piecewise trend fitting to estimate warming rates over different historical periods.

### Project 3: Visualization of Gravitational Vector Fields
- **Related Module:** Module 2 - Mathematical Physics I
- **Dataset Nature:** Synthetic 2D/3D grid generated from Newton's inverse-square law
- **Problems:**
  1. Compute gravitational field vectors around one and two point masses on a 2D Cartesian grid.
  2. Generate quiver and streamline visualizations showing gravitational attraction and equipotential contours.
  3. Analyze radial field strength decay ($1/r^2$) and verify $\nabla \times \vec{g} = \vec{0}$ numerically.

### Project 4: Matrix Transformations of Particle Coordinates
- **Related Module:** Module 2 - Mathematical Physics I
- **Dataset Nature:** Synthetic coordinate arrays representing 2D/3D particle ensembles
- **Problems:**
  1. Generate a structured set of particle coordinates (e.g., a lattice or rigid polygon) in 2D space.
  2. Implement matrix transformations for rotation, anisotropic scaling, reflection, and shear using explicit matrix multiplication.
  3. Visualize original vs. transformed configurations and verify determinant and eigenvalue properties.

### Project 5: Numerical Differentiation of Experimental Motion Data
- **Related Module:** Module 3 - Mathematical Physics II
- **Dataset:** Bundled [experimental_motion.csv](../data/experimental_motion.csv) (plus synthetic noisy trajectories)
- **Problems:**
  1. Implement forward, backward, and central difference methods to compute velocity from position data.
  2. Compute acceleration using second-order central differences and examine noise amplification.
  3. Analyze step-size error scaling across different grid spacings $h$ and smoothing windows.

### Project 6: Numerical Integration for Work and Energy Calculation
- **Related Module:** Module 3 - Mathematical Physics II
- **Dataset Nature:** Analytical and tabulated force/velocity functions
- **Problems:**
  1. Compute displacement by numerically integrating velocity profiles and mechanical work by integrating force along a path.
  2. Implement both the composite trapezoidal rule and Simpson's 1/3 rule from scratch.
  3. Plot absolute integration error against subinterval count $N$ on a log-log scale to compare convergence rates.

### Project 7: Computational Study of Projectile Motion
- **Related Module:** Module 4 - Particle Dynamics I
- **Dataset Nature:** Simulated trajectories generated from Newton's equations of motion
- **Problems:**
  1. Simulate 2D projectile motion across launch angles ($15^\circ$ to $75^\circ$) and initial speeds, both in vacuum and with linear air drag.
  2. Plot full trajectory families and mark maximum height and range on the curves.
  3. Determine the optimal launch angle numerically and compare vacuum ($45^\circ$) against drag-modified motion.

### Project 8: Particle Motion Under Constant and Variable Acceleration
- **Related Module:** Module 4 - Particle Dynamics I
- **Dataset Nature:** Simulated 1D kinematics and bouncing-body trajectories
- **Problems:**
  1. Simulate particle motion under constant acceleration and time-varying acceleration $a(t)$ using Euler-Cromer and RK4.
  2. Plot position, velocity, and acceleration versus time in a synchronized multi-panel figure.
  3. Verify the work-energy theorem and track total mechanical energy error across step sizes.

### Project 9: Two-Dimensional Particle Trajectory and Orbit Simulation
- **Related Module:** Module 4 - Particle Dynamics I
- **Dataset Nature:** Simulated 2D trajectories under central and uniform forces
- **Problems:**
  1. Integrate 2D equations of motion for varying initial velocity vectors under inverse-square or central power-law forces.
  2. Visualize bound and unbound orbits in 2D space.
  3. Verify conservation of angular momentum $L_z$ and total mechanical energy $E$ over multiple orbital periods.

### Project 10: Numerical Simulation of Simple and Damped Harmonic Motion
- **Related Module:** Module 5 - Particle Dynamics II
- **Dataset Nature:** Simulated oscillator time series
- **Problems:**
  1. Simulate SHM and damped oscillations using forward Euler, Euler-Cromer, and RK4 integrators.
  2. Generate displacement, velocity, acceleration, and phase-space ($x, v$) plots.
  3. Compare kinetic, potential, and total energy conservation across integrators and damping regimes.

---

## Project Deliverables and Templates

Start from the files in `templates/`:
- [templates/project_module_template.py](templates/project_module_template.py): Reusable Python solver module
- [templates/project_notebook_template.ipynb](templates/project_notebook_template.ipynb): Structured Jupyter Notebook for plots and interpretation
- [templates/report_outline.md](templates/report_outline.md): Short report outline

Each group submission must include:
1. Clean, documented Python source code (`.py`)
2. Executed Jupyter Notebook (`.ipynb`, verified with **Kernel -> Restart & Run All**) and exported `.pdf`
3. Labeled scientific plots with physical units
4. Short project report explaining numerical methods and physical interpretation

---

## Evaluation Criteria

See [../RUBRIC.md](../RUBRIC.md) for the 100-point rubric covering:
- Algorithm Design and Mathematical Formulation (25 pts)
- Code Quality and Reproducibility (25 pts)
- Scientific Visualization (25 pts)
- Physical Analysis, Report, and Viva (25 pts)

---

Course Developed by Dr. Sharad Chandra Tripathi | School of Advanced Sciences and Languages | VIT Bhopal University
