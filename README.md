Project 01: Petroleum Engineering Calculator

Author: Ibrahim Adnan Aminu
Institution: Bayero University Kano (BUK)
Department: Petroleum Engineering
Language: Python

Project Overview

A Python application for performing basic petroleum engineering calculations. It demonstrates programming, engineering problem-solving, input validation, and automated testing.

Features

* Drilling interval calculation
* Rate of penetration (ROP)
* Total production calculation
* Drilling cost estimation
* Hydrostatic pressure calculation
* Input validation and error handling
* Command-line reporting

Engineering Equations

1. Drilling interval = Final MD − Initial MD
2. ROP = Drilling interval ÷ Drilling time
3. Total production = Daily production × Production days
4. Drilling cost = Daily drilling cost × Drilling days
5. Hydrostatic pressure (bar) = 0.0981 × Mud weight (g/cm³) × TVD (m)

Hydrostatic pressure uses true vertical depth (TVD), not measured depth (MD).

Testing

The project has a reported test result of:

* 61 tests passed
* 0 failures
* 0 errors

Run tests using:

python -m unittest -v

Installation and Usage

Requires Python 3.8 or later.

Clone the repository:

git clone https://github.com/Ibrahim26169658/petroleum-engineering-calculator.git
cd petroleum-engineering-calculator

Run the application:

python calculator.py

Repository Contents

* calculator.py — Main application
* test_calculator.py — Automated tests
* TEST_RESULTS.txt — Test results
* TECHNICAL_DOCUMENTATION.md — Technical documentation
* SAMPLE_RUN_OUTPUT.txt — Sample calculation output
* screenshots/ — Project screenshots

Limitations

This is an educational prototype. Its calculations use simplified assumptions and are not approved for operational engineering decisions. All results should be independently verified.

Author

Ibrahim Adnan Aminu
Petroleum Engineering Student
Bayero University Kano
