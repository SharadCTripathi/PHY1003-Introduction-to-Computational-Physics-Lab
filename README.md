<p align="center">
  <img src="assets/course_banner.png" width="100%">
</p>

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![NumPy](https://img.shields.io/badge/NumPy-Scientific-orange)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-green)
![Google Classroom](https://img.shields.io/badge/LMS-Google%20Classroom-yellow)
![GitHub Classroom](https://img.shields.io/badge/Platform-GitHub%20Classroom-black)

# PHY1003 - Introduction to Computational Physics

Course materials, Python problem templates, tutorials, and project guidelines for **PHY1003 - Introduction to Computational Physics** (Course Type: **LTP**, **4 Credits**, **40 Lecture Hours**), aligned with [PHYSICS_LTP_PHY1003_Introduction to Computational Physics.pdf](PHYSICS_LTP_PHY1003_Introduction%20to%20Computational%20Physics.pdf).

---

## Course Outcomes (CO1-CO4)

| CO | Description |
| :--- | :--- |
| **CO1** | Utilize computers to formulate and solve basic problems in physics |
| **CO2** | Use the computational tools and methodology to communicate ideas and explanations |
| **CO3** | Numerically solve the linear and non-linear system of equations |
| **CO4** | Develop the basic understanding of scientific simulation and modeling |

---

## Coding Workflow and Course Structure

This repository is designed for students working from **Anaconda Command Prompt** with standard text editors (**Notepad**, **Python IDLE**, or **Spyder**) as well as local **Jupyter Notebook**:

- **Modules 1-3 (`Lab01`-`Lab14`):** Standalone Python scripts (`.py`) executed from Anaconda Command Prompt (`python -m ...`). Students write core numerical methods from first principles to build solid Python and algorithmic fluency.
- **Modules 4-5 (`Lab15`-`Lab26`) and Final Project:** Modular Python solver files (`.py`) paired with local Anaconda Jupyter Notebooks (`.ipynb`) for plotting particle trajectories, phase-space diagrams, and oscillatory motion.
- **Individualized Parameters (`src/seeding.py`):** Each lab computes student-specific physical parameters from the student's university registration number for independent practice and reproducible grading.
- **Google Classroom and GitHub Classroom Support:** Standardized evaluation rubrics ([RUBRIC.md](RUBRIC.md)), self-check functions ([src/checks.py](src/checks.py)), and automated checks ([.github/workflows/classroom.yml](.github/workflows/classroom.yml)).

---

## Quick Start (Anaconda Command Prompt)

```bash
git clone https://github.com/SharadCTripathi/PHY1003-Introduction-to-Computational-Physics-Lab.git
cd PHY1003-Introduction-to-Computational-Physics-Lab
pip install -r requirements.txt
python setup/verify_environment.py
python -m setup.Lab00_Python_Quickstart
```

See [setup/README.md](setup/README.md) for editor setup and Google Classroom submission instructions.

---

## Course Modules

| Section | Title | Lecture Hrs | COs | Format | Folder |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Setup** | Environment Check and Python Quickstart | - | - | `.py` | [setup/](setup/README.md) |
| **Module 1** | Basic Data Operations (`Lab01`-`Lab04` + Tutorial) | 5 | CO2 | `.py` | [Module1_Basic_Data_Operations/](Module1_Basic_Data_Operations/README.md) |
| **Module 2** | Mathematical Physics I (`Lab05`-`Lab08` + Tutorial) | 8 | CO1-CO3 | `.py` | [Module2_Mathematical_Physics_I/](Module2_Mathematical_Physics_I/README.md) |
| **Module 3** | Mathematical Physics II (`Lab09`-`Lab14` + Tutorial) | 10 | CO1-CO3 | `.py` | [Module3_Mathematical_Physics_II/](Module3_Mathematical_Physics_II/README.md) |
| **Module 4** | Particle Dynamics I (`Lab15`-`Lab20` + Tutorial) | 8 | CO1-CO4 | `.py` + `.ipynb` | [Module4_Particle_Dynamics_I/](Module4_Particle_Dynamics_I/README.md) |
| **Module 5** | Particle Dynamics II (`Lab21`-`Lab26` + Tutorial) | 7 | CO1-CO4 | `.py` + `.ipynb` | [Module5_Particle_Dynamics_II/](Module5_Particle_Dynamics_II/README.md) |
| **Guest Lecture** | Contemporary Topic in Computational Physics | 2 | CO1-CO4 | Reading | [Contemporary_Topic/](Contemporary_Topic/README.md) |
| **Final Project** | Computational Physics Investigation (10 Topics) | - | CO1-CO4 | `.py` + `.ipynb` | [Final_Project/](Final_Project/README.md) |

See [SYLLABUS_MAPPING.md](SYLLABUS_MAPPING.md) for the weekly schedule and [data/README.md](data/README.md) for the included CSV datasets.

---

## Prescribed Textbooks and References

### Text Books
1. B. A. Stickler, E. Schachinger, *Basic Concepts in Computational Physics*, Springer (2016).
2. R. H. Landau, M. J. Paez, C. C. Bordeianu, *Computational Physics: Problem Solving with Python*, Wiley-VCH (2015).

### Reference Books
1. P. O. J. Scherer, *Computational Physics: Simulation of Classical and Quantum Systems*, Springer (2017).
2. W. R. Gibbs, *Computation in Modern Physics*, World Scientific (2006).
3. H. Gould, J. Tobochnik, H. Christian, *Computer Simulation Methods: Application to Physical Systems*, Addison Wesley (2007).

---

## Citation and License

- Python code templates and test files are licensed under the **MIT License**; course manuals and datasets are licensed under **CC BY-NC 4.0** (see [LICENSE](LICENSE)).
- If you use this material for teaching, research, or academic purposes, please cite:

> Tripathi, S. C. (2026). *PHY1003 - Introduction to Computational Physics*. School of Advanced Sciences and Languages, VIT Bhopal University. GitHub Repository.
