Project 01: Petroleum Engineering Calculator

A Python-Based Engineering Calculation and Reporting Application

Author: Ibrahim Adnan Aminu
Institution: Bayero University Kano (BUK)
Department: Petroleum Engineering
Programming Language: Python
Project Version: 1.0.0

⸻

1. Project Overview

The Petroleum Engineering Calculator is an educational Python application developed to perform selected drilling and production engineering calculations.

The project demonstrates how programming can support basic petroleum engineering computations through reusable functions, input validation, error handling, automated testing, and structured engineering reports.

It is designed for petroleum engineering students, Python learners, and individuals interested in applying software development to oil and gas engineering problems.

2. Key Features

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

The application implements the following basic engineering relationships.

3.1 Drilling Interval

Drilling Interval (m) = Final Measured Depth (m) − Initial Measured Depth (m)

3.2 Rate of Penetration (ROP)

ROP (m/hr) = Drilling Interval (m) ÷ Drilling Time (hr)

3.3 Total Production

Total Production (bbl) = Daily Production Rate (bbl/day) × Production Days (days)

3.4 Drilling Cost

Total Drilling Cost = Daily Drilling Cost × Drilling Days

3.5 Hydrostatic Pressure

Hydrostatic Pressure (bar) = 0.0981 × Mud Weight (g/cm³) × TVD (m)

Engineering note: Hydrostatic pressure is calculated using True Vertical Depth (TVD), not Measured Depth (MD). This distinction is important when evaluating deviated wells.

4. Sample Engineering Calculation

Example Well: Taura-1

The following example uses illustrative input assumptions to demonstrate the calculations.

Parameter	Sample Input	Calculated Result
Initial measured depth	2,500 m	
Final measured depth	3,000 m	500 m interval
Drilling time	20 hours	25 m/hr ROP
Daily production rate	850 bbl/day	
Production period	30 days	25,500 bbl
Mud weight	1.25 g/cm³	
True vertical depth	2,400 m	294.30 bar
Daily drilling cost	NGN 100,000	
Drilling period	20 days	NGN 2,000,000

These values are illustrative educational examples, not actual field measurements or operational recommendations.

5. Input Validation and Error Handling

The application validates input data before performing calculations.

It handles:

* Empty or invalid well and operator names
* Negative measurements and costs
* Invalid depth relationships
* Zero drilling time
* Incorrect numerical data types
* Boolean values supplied where numerical inputs are expected
* NaN and infinite values
* Extremely large numerical inputs
* Invalid currency-code formats

Calculation results are also checked to prevent non-finite numerical outputs.

6. Automated Testing and Quality Assurance

The project includes an automated test suite implemented using Python's built-in unittest framework.

Latest Verified Test Results

Test Metric                 Result
Total Tests                 84
Passed                      84
Failed                      0
Errors                      0

Final Status: ALL 84 TESTS PASSED

Verification Date: 20 December 2026
Verification Environment: Google Colab

Test Execution Command

python -m unittest -v test_calculator.py

Test Coverage

* Drilling interval calculations
* Rate of Penetration (ROP)
* Total production calculations
* Drilling cost calculations
* Hydrostatic pressure calculations
* Input validation and error handling
* Boundary conditions
* Well data validation
* Engineering report generation

Additional Quality Checks

The following checks were recorded in the earlier verification:

* Ruff Linting: PASSED
* Python Compilation: PASSED
* Package Build: PASSED
* GitHub Synchronization: VERIFIED

Verification note: The 84-test result was verified on 20 December 2026. The additional quality checks above retain their earlier recorded verification date of 4 December 2026. Re-run them after code changes to confirm their current status.

Verification Commands

Run automated unit tests:

python -m unittest -v test_calculator.py

Run code-quality checks:

ruff check .

Compile Python files:

python -m py_compile calculator.py test_calculator.py

Build the package:

python -m build

7. Installation and Usage

Requirements

* Python 3.8 or later
* pip
* Git (for cloning the repository)

Step 1: Clone the Repository

git clone https://github.com/Ibrahim26169658/petroleum-engineering-calculator.git

Step 2: Enter the Project Directory

cd petroleum-engineering-calculator

Step 3: Install the Application

python -m pip install .

Step 4: Launch the Application

petroleum-calculator

Alternatively, run the Python file directly:

python calculator.py

Step 5: Build Distribution Packages

Install the build tool:

python -m pip install build

Build the source distribution and wheel:

python -m build

Generated distribution files are placed in the dist/ directory.

8. Technologies Used

* Python
* Python unittest
* Ruff
* Git and GitHub
* Google Colab
* Setuptools
* Python packaging tools

The application uses Python’s standard library at runtime and does not require external runtime dependencies.

9. Project Structure

petroleum-engineering-calculator/
│
├── calculator.py
├── test_calculator.py
├── README.md
├── TEST_RESULTS.txt
├── TECHNICAL_DOCUMENTATION.md
├── SAMPLE_RUN_OUTPUT.txt
├── pyproject.toml
├── requirements.txt
├── LICENSE
│
├── docs/
│
├── screenshots/
│
├── Project 01.pdf
└── Project_01_Petroleum_Engineering_Calculator_Report.pdf

10. Limitations and Engineering Disclaimer

This application is an educational software prototype developed to demonstrate basic petroleum engineering calculations and Python programming practices.

It uses simplified engineering assumptions and does not replace professional engineering software, field measurements, approved engineering standards, or qualified engineering judgment.

The application has not been certified or approved for operational oilfield or safety-critical engineering decisions.

All input data, calculations, assumptions, and results must be independently verified before any real-world application.

11. Author

Ibrahim Adnan Aminu
Petroleum Engineering Student
Bayero University Kano (BUK)

GitHub Profile:
https://github.com/Ibrahim26169658

Project Repository:
https://github.com/Ibrahim26169658/petroleum-engineering-calculator

⸻

Project 01 — Applying Python Programming to Petroleum Engineering Problems.


## Testing

### Latest Recorded Test Evidence

The latest recorded verification produced:

- 84 tests passed.
- 3 subtests passed.
- Zero failures.
- Zero errors.

These results represent the recorded test run.
Run the test suite again against the current repository
version to independently confirm the results.




## Complete Project 01 User Manual

KADAB Energy Group provides a practical guide explaining
how to install, operate, test, and demonstrate Project 01.

The manual covers:

- Project installation and setup.
- Google Colab operation.
- Engineering calculations and formulas.
- Command-line operation.
- Automated testing.
- Independent calculation checks.
- Troubleshooting.
- Demonstrating the calculator to petroleum engineers.

[Read the Complete Project 01 User Manual](KADAB_PROJECT_01_COMPLETE_MANUAL.md)

