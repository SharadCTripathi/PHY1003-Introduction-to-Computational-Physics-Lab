# Final Project: Computational Physics Investigation

Your final project is a chance to bring together everything we learned across **Basic Data Operations**, **Mathematical Physics**, and **Particle Dynamics**. Working in **groups of 2 to 3 students**, you will design an algorithm, write clean Python code, explore how parameters change physical behavior, and explain what your results mean.

---

## Choose One of the 10 Approved Projects

Pick **one project** below as a group and complete **all of its tasks**.

### Project 1: Analysis of Solar Activity Data
- **Related Module:** Module 1 - Basic Data Operations
- **Dataset:** Use our bundled [silso_sunspots_sample.csv](../data/silso_sunspots_sample.csv) (or explore the full WDC-SILSO archive at https://www.sidc.be/silso/datafiles)
- **What You Will Do:**
  1. Load the monthly sunspot series and plot solar activity over multiple decades.
  2. Compute moving averages (such as a 13-month smoothed curve) and estimate the solar cycle period.
  3. Compare monthly and yearly averages and identify solar maximum and minimum years.

### Project 2: Global Temperature Data Visualization
- **Related Module:** Module 1 - Basic Data Operations
- **Dataset:** Use our bundled [nasa_giss_temp_sample.csv](../data/nasa_giss_temp_sample.csv) (or check NASA GISS at https://data.giss.nasa.gov/gistemp/)
- **What You Will Do:**
  1. Plot long-term temperature anomalies alongside 5-year and 10-year moving averages.
  2. Create heatmaps or 2D surface plots comparing seasonal (`DJF`, `JJA`) and annual temperature anomalies across decades.
  3. Fit linear trends to estimate warming rates across different time spans.

### Project 3: Visualization of Gravitational Vector Fields
- **Related Module:** Module 2 - Mathematical Physics I
- **Dataset:** Synthetic 2D/3D grid generated from Newton's inverse-square law
- **What You Will Do:**
  1. Compute gravitational field vectors around one and two point masses on a 2D grid.
  2. Generate quiver and streamline plots showing field direction together with equipotential contours.
  3. Check how field strength decays as $1/r^2$ and verify $\nabla \times \vec{g} = \vec{0}$ numerically.

### Project 4: Matrix Transformations of Particle Coordinates
- **Related Module:** Module 2 - Mathematical Physics I
- **Dataset:** Synthetic 2D/3D particle coordinate arrays
- **What You Will Do:**
  1. Create a structured 2D shape or lattice of particle positions.
  2. Apply rotation, scaling, reflection, and shear matrices using explicit matrix multiplication.
  3. Plot the original and transformed shapes side by side and inspect determinant and eigenvalue effects.

### Project 5: Numerical Differentiation of Experimental Motion Data
- **Related Module:** Module 3 - Mathematical Physics II
- **Dataset:** Bundled [experimental_motion.csv](../data/experimental_motion.csv) (plus your own synthetic noisy curves)
- **What You Will Do:**
  1. Use forward, backward, and central differences to estimate velocity from position data.
  2. Compute acceleration using second-order differences and observe how measurement noise gets amplified.
  3. Compare numerical errors across different step sizes and smoothing windows.

### Project 6: Numerical Integration for Work and Energy Calculation
- **Related Module:** Module 3 - Mathematical Physics II
- **Dataset:** Analytical and tabulated force/velocity functions
- **What You Will Do:**
  1. Compute displacement by integrating velocity and work by integrating force along a path.
  2. Write both the composite trapezoidal rule and Simpson's 1/3 rule from scratch.
  3. Plot absolute error versus number of subintervals $N$ on a log-log scale to compare convergence.

### Project 7: Computational Study of Projectile Motion
- **Related Module:** Module 4 - Particle Dynamics I
- **Dataset:** Simulated projectile trajectories
- **What You Will Do:**
  1. Simulate 2D projectiles across launch angles ($15^\circ$ to $75^\circ$) and initial speeds, both in vacuum and with air drag.
  2. Plot trajectory families and mark peak height and horizontal range clearly.
  3. Find the optimal launch angle numerically and compare vacuum ($45^\circ$) against drag-modified motion.

### Project 8: Particle Motion Under Constant and Variable Acceleration
- **Related Module:** Module 4 - Particle Dynamics I
- **Dataset:** Simulated 1D kinematics and bouncing-body data
- **What You Will Do:**
  1. Simulate motion under constant and time-varying acceleration $a(t)$ using Euler-Cromer and RK4.
  2. Plot position, velocity, and acceleration together versus time.
  3. Verify the work-energy theorem and track total energy error across step sizes.

### Project 9: Two-Dimensional Particle Trajectory and Orbit Simulation
- **Related Module:** Module 4 - Particle Dynamics I
- **Dataset:** Simulated 2D orbits and trajectories
- **What You Will Do:**
  1. Integrate 2D motion for different initial velocity vectors under central forces.
  2. Plot bound and unbound trajectories in 2D space.
  3. Check conservation of angular momentum $L_z$ and total mechanical energy $E$ over multiple orbits.

### Project 10: Numerical Simulation of Simple and Damped Harmonic Motion
- **Related Module:** Module 5 - Particle Dynamics II
- **Dataset:** Simulated oscillator time series
- **What You Will Do:**
  1. Simulate undamped and damped harmonic oscillators using Euler, Euler-Cromer, and RK4.
  2. Plot displacement, velocity, acceleration, and phase-space ($x, v$) portraits.
  3. Compare energy conservation and decay across integrators and damping regimes.

---

## Starter Templates and What to Submit

To save you setup time, start from the templates inside `templates/`:
- [templates/project_module_template.py](templates/project_module_template.py): Clean `.py` solver module
- [templates/project_notebook_template.ipynb](templates/project_notebook_template.ipynb): Structured Jupyter Notebook
- [templates/report_outline.md](templates/report_outline.md): Short report guide

When your group submits, make sure you include:
1. Your Python source code (`.py`)
2. Your executed Jupyter Notebook (`.ipynb`, after running **Kernel -> Restart & Run All**) and exported `.pdf`
3. Well-labeled plots with physical units
4. A short report explaining your numerical method and physical conclusions

See [../RUBRIC.md](../RUBRIC.md) for the full 100-point breakdown.
