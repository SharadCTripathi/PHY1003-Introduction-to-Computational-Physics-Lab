<p align="center">
  <img src="assets/course_banner.png" width="100%">
</p>

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![NumPy](https://img.shields.io/badge/NumPy-Scientific-orange)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-green)
![Google Classroom](https://img.shields.io/badge/LMS-Google%20Classroom-yellow)
![GitHub Classroom](https://img.shields.io/badge/Platform-GitHub%20Classroom-black)

# PHY1003 - Introduction to Computational Physics

Welcome to **PHY1003 - Introduction to Computational Physics**! In this 4-credit course (40 lecture hours, LTP format), we use Python to turn physics equations into working simulations, data visualizations, and numerical experiments. Everything in this repository follows our official syllabus: [PHYSICS_LTP_PHY1003_Introduction to Computational Physics.pdf](PHYSICS_LTP_PHY1003_Introduction%20to%20Computational%20Physics.pdf).

---

## What You Will Learn (Course Outcomes)

By the end of the semester, you will be able to:

| CO | What You Will Be Able to Do |
| :--- | :--- |
| **CO1** | Formulate and solve physics problems step by step using a computer |
| **CO2** | Use computational tools and clear plots to explain physical behavior |
| **CO3** | Solve linear and non-linear systems of equations numerically |
| **CO4** | Build and test your own scientific simulations and physical models |

---

## How We Code and Learn Together

We have structured the workflow so you build genuine Python skill before moving into interactive notebooks:

- **Modules 1 to 3 (`Lab01`–`Lab14`):** You will write standalone Python scripts (`.py`) in a plain editor such as **Notepad**, **Python IDLE**, or **Spyder**, and run them yourself from **Anaconda Command Prompt** (`python -m ...`). Writing loops, conditions, and numerical methods from first principles helps you understand how every step works—and prepares you directly for writing clean code and algorithms on paper as well.
- **Modules 4 and 5 (`Lab15`–`Lab26`) & Final Project:** Once you are comfortable with Python functions and arrays, you will keep your physics solver in a clean `.py` file and pair it with a local **Jupyter Notebook** (`.ipynb`) to explore particle trajectories, phase-space ellipses, and oscillations interactively.
- **Your Own Parameters (`src/seeding.py`):** In several labs, entering your **Registration Number** generates your own set of physical constants. Compare methods with your classmates, but make sure you understand and run your own numbers and plots!
- **Google Classroom and GitHub Classroom:** Submit your completed scripts, notebooks, and PDF reports in Google Classroom according to [RUBRIC.md](RUBRIC.md). Automated sanity checks are also included in [src/checks.py](src/checks.py) and [.github/workflows/classroom.yml](.github/workflows/classroom.yml).

---

## Getting Started in 4 Quick Commands

Open **Anaconda Command Prompt** and run:

```bash
git clone https://github.com/SharadCTripathi/PHY1003-Introduction-to-Computational-Physics-Lab.git
cd PHY1003-Introduction-to-Computational-Physics-Lab
pip install -r requirements.txt
python setup/verify_environment.py
python -m setup.Lab00_Python_Quickstart
```

If this is your first time using Anaconda Prompt or Python, read [setup/README.md](setup/README.md) first—it walks you through every step slowly and clearly.

---

## Course Roadmap and Folders

| Section | What We Cover | Hrs | COs | Format | Folder |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Setup** | Environment check and Python refresher | - | - | `.py` | [setup/](setup/README.md) |
| **Module 1** | Basic Data Operations (`Lab01`–`Lab04` + Tutorial) | 5 | CO2 | `.py` | [Module1_Basic_Data_Operations/](Module1_Basic_Data_Operations/README.md) |
| **Module 2** | Mathematical Physics I (`Lab05`–`Lab08` + Tutorial) | 8 | CO1–CO3 | `.py` | [Module2_Mathematical_Physics_I/](Module2_Mathematical_Physics_I/README.md) |
| **Module 3** | Mathematical Physics II (`Lab09`–`Lab14` + Tutorial) | 10 | CO1–CO3 | `.py` | [Module3_Mathematical_Physics_II/](Module3_Mathematical_Physics_II/README.md) |
| **Module 4** | Particle Dynamics I (`Lab15`–`Lab20` + Tutorial) | 8 | CO1–CO4 | `.py` + `.ipynb` | [Module4_Particle_Dynamics_I/](Module4_Particle_Dynamics_I/README.md) |
| **Module 5** | Particle Dynamics II (`Lab21`–`Lab26` + Tutorial) | 7 | CO1–CO4 | `.py` + `.ipynb` | [Module5_Particle_Dynamics_II/](Module5_Particle_Dynamics_II/README.md) |
| **Guest Lecture** | Contemporary Topic in Computational Physics | 2 | CO1–CO4 | Reading | [Contemporary_Topic/](Contemporary_Topic/README.md) |
| **Final Project** | Group Physics Investigation (10 Topics) | - | CO1–CO4 | `.py` + `.ipynb` | [Final_Project/](Final_Project/README.md) |

You can check the week-by-week plan in [SYLLABUS_MAPPING.md](SYLLABUS_MAPPING.md) and see the included offline datasets in [data/README.md](data/README.md).

---

## Books We Follow

### Textbooks
1. B. A. Stickler, E. Schachinger, *Basic Concepts in Computational Physics*, Springer (2016).
2. R. H. Landau, M. J. Paez, C. C. Bordeianu, *Computational Physics: Problem Solving with Python*, Wiley-VCH (2015).

### Reference Books
1. P. O. J. Scherer, *Computational Physics: Simulation of Classical and Quantum Systems*, Springer (2017).
2. W. R. Gibbs, *Computation in Modern Physics*, World Scientific (2006).
3. H. Gould, J. Tobochnik, H. Christian, *Computer Simulation Methods: Application to Physical Systems*, Addison Wesley (2007).

---

## License and Citation

- Python code templates and test scripts are shared under the **MIT License**; lab manuals and datasets are shared under **CC BY-NC 4.0** (see [LICENSE](LICENSE)).
- If you use this material in your teaching or study, please cite:

> Tripathi, S. C. (2026). *PHY1003 - Introduction to Computational Physics*. School of Advanced Sciences and Languages, VIT Bhopal University. GitHub Repository.
