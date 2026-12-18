# Week 0 - Getting Your Computer Ready (PHY1003)

Before we dive into physics simulations, let us make sure Python and Anaconda work smoothly on your machine. Follow these steps once, and you will be ready for the whole semester.

---

## 1. Setting Up Anaconda

1. Install **Anaconda Distribution** (Python 3.10 or newer) on your laptop if it is not already installed on your lab PC.
2. Open **Anaconda Prompt** (on Windows) or **Terminal** (on macOS/Linux).
3. Move into your downloaded or cloned course folder:
   ```bash
   cd path\to\PHY1003-Introduction-to-Computational-Physics-Lab
   ```
4. Install any missing packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Run our quick check script:
   ```bash
   python setup/verify_environment.py
   ```
   When everything is in place, you will see `ENVIRONMENT READY FOR PHY1003`.

---

## 2. How You Will Work Each Week

### Modules 1 to 3 (`Lab01`–`Lab14`): Writing Python Scripts (`.py`)
You can write your code in **Notepad**, **Notepad++**, **Python IDLE** (type `idle` in Anaconda Prompt), or **Spyder** (type `spyder` in Anaconda Prompt). If you are used to Notepad, try **Python IDLE** or **Spyder** too—they highlight syntax and show line numbers without writing code for you, which saves a lot of time hunting missing colons or spaces.

To run any lab, always run from the **main repository folder** using `python -m`:
```bash
python -m Module1_Basic_Data_Operations.Lab01_Intro_Scientific_Computing.lab01_starter
```
Running with `python -m` is a helpful habit because Python automatically finds `src/` and `data/` on Windows, macOS, and Linux.

### Modules 4 and 5 (`Lab15`–`Lab26`) and Final Project: Solver + Notebook
1. First complete and test your physics functions in `labXX_solver.py`:
   ```bash
   python -m Module4_Particle_Dynamics_I.Lab15_Linear_Motion.lab15_solver
   ```
2. Next, launch your local **Jupyter Notebook** right from Anaconda Prompt:
   ```bash
   jupyter notebook
   ```
3. Open `labXX_simulation.ipynb` in your browser. Before saving your final work, always click **Kernel -> Restart & Run All** so every cell runs cleanly from top to bottom, then export a PDF (`File -> Print -> Save as PDF`) for Google Classroom.

---

## 3. What to Upload on Google Classroom

For every lab assignment, make sure you include:
1. Your code renamed with your **Registration Number**:
   - Modules 1–3: `<RegistrationNumber>_labXX.py` along with the plot images saved in `outputs/` (or combined into `<RegistrationNumber>_LabXX_Report.pdf`).
   - Modules 4–5: `<RegistrationNumber>_labXX_solver.py`, `<RegistrationNumber>_labXX_simulation.ipynb`, and `<RegistrationNumber>_LabXX_Report.pdf`.
2. Verify that all `[PASS]` self-checks appear when you run your file, and be ready to explain how changing a physical parameter affects your plot during lab checkoff!
