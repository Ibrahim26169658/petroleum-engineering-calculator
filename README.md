# Project 01: Petroleum Engineering Calculator

Author: Ibrahim Adnan Aminu
Institution: Bayero University Kano (BUK)
Department: Petroleum Engineering
Programming Language: Python

## Project Overview

The Petroleum Engineering Calculator is a Python application developed to perform basic petroleum engineering calculations accurately and efficiently.

It is designed as an educational engineering tool for students and beginners learning Python programming and petroleum engineering applications.

## Features

* Drilling interval calculation
* Rate of Penetration (ROP) calculation
* Total production calculation
* Drilling cost estimation
* Hydrostatic pressure calculation
* Input validation and error handling
* Structured engineering reports
* Command-line interface

## Engineering Formulas

1. Drilling Interval

Drilling Interval = Final Measured Depth − Initial Measured Depth

2. Rate of Penetration

ROP = Drilling Interval / Drilling Time

3. Total Production

Total Production = Daily Production Rate × Production Days

4. Drilling Cost

Total Drilling Cost = Daily Drilling Cost × Drilling Days

5. Hydrostatic Pressure

Hydrostatic Pressure (bar) = 0.0981 × Mud Weight (g/cm³) × TVD (m)

Hydrostatic pressure uses True Vertical Depth (TVD), not Measured Depth (MD).

## Sample Calculation

Example well: Taura-1

* Drilling interval: 500 m
* Rate of penetration: 25 m/hr
* Total production: 25,500 bbl
* Hydrostatic pressure: 294.30 bar
* Total drilling cost: NGN 2,000,000.00

## Input Validation

The application checks user inputs and rejects invalid values, including negative measurements, invalid depths, zero drilling time, non-finite numbers and incorrect data types.

## Testing

The project includes automated unit tests using Python’s unittest framework.

Latest recorded test results:

* Total tests: 61
* Passed: 61
* Failed: 0
* Errors: 0

Run the tests using:

python -m unittest -v

## Installation and Usage

Requirement: Python 3.8 or later.

Clone the repository:

git clone https://github.com/Ibrahim26169658/petroleum-engineering-calculator.git
cd petroleum-engineering-calculator

Run the calculator:

python calculator.py

Run tests:

python -m unittest -v


## Technologies Used

* Python
* unittest
* GitHub
* Google Colab

The project uses Python’s standard library and requires no external dependencies.

## Project Structure
```text
petroleum-engineering-calculator/
├── calculator.py
├── test_calculator.py
├── README.md
├── TEST_RESULTS.txt
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── LICENSE
├── docs/
└── screenshots/
```
## Limitations

This project is an educational prototype. It uses simplified engineering assumptions and is not approved for operational engineering decisions. All results should be independently verified.

## Author

Ibrahim Adnan Aminu
Petroleum Engineering Student
Bayero University Kano (BUK)
