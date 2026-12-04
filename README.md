Project 01: Petroleum Engineering Calculator

Author: Ibrahim Adnan Aminu
Institution: Bayero University Kano (BUK)
Department: Petroleum Engineering
Programming Language: Python
Version: 1.0.0

1. Project Overview

The Petroleum Engineering Calculator is an educational Python application designed to perform selected drilling and production engineering calculations.

The application demonstrates how programming can support basic petroleum engineering computations through structured functions, input validation, error handling, automated testing, and engineering reports.

It is intended for petroleum engineering students, beginners in Python programming, and educational demonstrations.

2. Features

* Drilling interval calculation
* Rate of Penetration (ROP) calculation
* Total production calculation
* Drilling cost estimation
* Hydrostatic pressure calculation
* Input validation and error handling
* Protection against non-finite and out-of-range calculation results
* Structured engineering reports
* Interactive command-line interface
* Automated unit testing

3. Engineering Formulas

3.1 Drilling Interval

Drilling Interval (m) = Final Measured Depth (m) − Initial Measured Depth (m)

3.2 Rate of Penetration (ROP)

ROP (m/hr) = Drilling Interval (m) / Drilling Time (hr)

3.3 Total Production

Total Production (bbl) = Daily Production Rate (bbl/day) × Production Days (days)

3.4 Drilling Cost

Total Drilling Cost = Daily Drilling Cost × Drilling Days

3.5 Hydrostatic Pressure

Hydrostatic Pressure (bar) = 0.0981 × Mud Weight (g/cm³) × TVD (m)

Important: Hydrostatic pressure is calculated using True Vertical Depth (TVD), not Measured Depth (MD). This distinction is particularly important for deviated wells.

4. Sample Calculation

Example well: Taura-1

Parameter	Result
Drilling interval	500 m
Rate of penetration	25 m/hr
Total production	25,500 bbl
Hydrostatic pressure	294.30 bar
Total drilling cost	NGN 2,000,000.00

These are illustrative results based on the sample input data.

5. Input Validation and Error Handling

The application validates input data before performing calculations.

It handles:

* Empty or invalid well and operator names
* Negative measurements and costs
* Invalid depth relationships
* Zero drilling time
* Incorrect numerical data types
* NaN and infinite values
* Extremely large numerical inputs
* Invalid currency-code formats

Calculation results are also checked to prevent non-finite numerical outputs.

6. Testing and Quality Assurance

### Latest Verified Test Results

| Test Metric | Result |
|---|---:|
| Total Tests | 68 |
| Passed | 68 |
| Failed | 0 |
| Errors | 0 |

**Final Status: ALL TESTS PASSED**

Additional quality checks:

- Ruff: All checks passed.
- Python compilation: Passed.
- Package build: Successful.
- Git synchronization: Verified.

Run tests:

    python -m unittest -v

Run linting:

    ruff check .

Compile Python files:

    python -m py_compile calculator.py test_calculator.py

Build package:

    python -m build

7. Installation and Usage

Requirements: Python 3.8 or later.

Clone the repository

git clone https://github.com/Ibrahim26169658/petroleum-engineering-calculator.git
cd petroleum-engineering-calculator

Install the package

python -m pip install .

Launch the installed application

petroleum-calculator

Alternatively, run the application directly:

python calculator.py

Build distribution packages

Install the build tool:

python -m pip install build

Build the source distribution and wheel:

python -m build

The generated distribution packages are placed in the dist/ directory.

8. Technologies Used

* Python
* Python unittest
* Ruff
* Git and GitHub
* Google Colab
* Python packaging tools (build and setuptools)

The application uses Python’s standard library at runtime and does not require external runtime dependencies.

9. Project Structure

petroleum-engineering-calculator/
├── calculator.py
├── test_calculator.py
├── README.md
├── TEST_RESULTS.txt
├── requirements.txt
├── pyproject.toml
├── LICENSE
├── .gitignore
├── docs/
├── reports/
└── screenshots/

10. Limitations and Engineering Disclaimer

This application is an educational prototype developed to demonstrate basic petroleum engineering calculations and Python programming practices.

It uses simplified engineering assumptions and does not replace professional engineering software, field measurements, engineering standards, or qualified engineering judgment.

It has not been certified or approved for operational engineering decisions. All calculations and input data must be independently verified before any real-world application.

11. Author

Ibrahim Adnan Aminu
Petroleum Engineering Student
Bayero University Kano (BUK)

GitHub: https://github.com/Ibrahim26169658

Repository: https://github.com/Ibrahim26169658/petroleum-engineering-calculator
