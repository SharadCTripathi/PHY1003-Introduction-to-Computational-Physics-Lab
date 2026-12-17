# Week 0 - Environment Setup and Execution Guide (PHY1003)

This guide explains how to set up Python using **Anaconda** and run all course programs from **Anaconda Command Prompt** using **Notepad**, **IDLE**, **Spyder**, or **Jupyter Notebook**.

---

## 1. Setting Up Anaconda

1. Install **Anaconda Distribution** (Python 3.10 or newer) on your computer if not already installed.
2. Open **Anaconda Prompt** (Windows) or **Terminal** (macOS/Linux).
3. Move into the repository folder:
   ```bash
   cd path\to\PHY1003-Introduction-to-Computational-Physics-Lab
   ```
4. Install any missing packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Check that all libraries and folders are ready:
   ```bash
   python setup/verify_environment.py
   ```
   You should see `ENVIRONMENT READY FOR PHY1003`.

---

## 2. Running Labs by Module

### Modules 1-3 (`Lab01`-`Lab14`): Python Scripts (`.py`)
Edit the starter script using **Notepad**, **Notepad++**, **Python IDLE** (type `idle` in Anaconda Prompt), or **Spyder** (type `spyder`). Using **IDLE** or **Spyder** gives syntax coloring and line numbers while keeping code writing completely independent.

Run any lab from the repository root using `python -m`:
```bash
python -m Module1_Basic_Data_Operations.Lab01_Intro_Scientific_Computing.lab01_starter
```
Running with `python -m` from the repository root ensures Python locates `src/` and `data/` automatically on Windows, macOS, and Linux.

### Modules 4-5 (`Lab15`-`Lab26`) and Final Project: `.py` Solver + Local Jupyter Notebook
1. First implement and test your solver functions in `labXX_solver.py`:
   ```bash
   python -m Module4_Particle_Dynamics_I.Lab15_Linear_Motion.lab15_solver
   ```
2. Launch local **Jupyter Notebook** from Anaconda Prompt:
   ```bash
   jupyter notebook
   ```
3. Open `labXX_simulation.ipynb`. Before saving, select **Kernel -> Restart & Run All** so every cell runs cleanly in order, then export as PDF (`File -> Print -> Save as PDF`) for Google Classroom.

---

## 3. Google Classroom Submission Checklist

1. Rename copies of your finished files with your registration number:
   - Modules 1-3: `<RollNo>_labXX.py` and the generated plot images from `outputs/` (or a combined `<RollNo>_LabXX_Report.pdf`).
   - Modules 4-5: `<RollNo>_labXX_solver.py`, `<RollNo>_labXX_simulation.ipynb`, and `<RollNo>_LabXX_Report.pdf`.
2. Confirm all `[PASS]` checks succeed and complete the in-lab oral parameter checkoff.
