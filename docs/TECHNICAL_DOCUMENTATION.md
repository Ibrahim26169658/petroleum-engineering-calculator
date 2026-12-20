# TECHNICAL DOCUMENTATION
## Petroleum Engineering Calculator

**Project:** Project 01 – Petroleum Engineering Calculator  
**Version:** 1.0.0  
**Institution:** Bayero University Kano (BUK)  
**Department:** Petroleum Engineering  
**Language:** Python  
**Application Type:** Educational Command-Line Application

## 1. Introduction

The Petroleum Engineering Calculator is an educational Python application designed to demonstrate basic drilling and production calculations.

It accepts well information, validates numerical inputs, performs engineering calculations, and generates a structured calculation report.

It is intended for learning and programming practice. It is not certified operational engineering software.

## 2. System Architecture

The application is organized into functional components.

### 2.1 Data Structure

The `WellData` dataclass stores:

- Well name and operator
- Initial and final measured depth
- Drilling time
- Daily production and production days
- Mud weight
- True vertical depth (TVD)
- Daily drilling cost and drilling days
- Currency code

The default currency code is NGN.

### 2.2 Input Validation

The validation system checks:

- Missing or invalid well names and operator names.
- Invalid currency codes.
- Non-numeric and boolean numerical inputs.
- NaN and infinity.
- Negative or invalid depths.
- Zero or negative drilling time.
- Negative production rates and production days.
- Invalid whole-number production days.
- Invalid mud weight.
- Negative TVD.
- TVD greater than final measured depth.
- Negative drilling costs and drilling days.

The `validate_well_data()` function returns a cleaned copy without modifying the original input object.

### 2.3 Calculation Functions

Each engineering calculation is implemented as an independent Python function to support testing, maintenance, and reuse.

## 3. Engineering Equations

### 3.1 Drilling Interval

Drilling Interval = Final Measured Depth - Initial Measured Depth

Unit: metres (m).

### 3.2 Rate of Penetration (ROP)

ROP = Drilling Interval / Drilling Time

Unit: metres per hour (m/hr).

### 3.3 Total Production

Total Production = Daily Production x Production Days

Unit: barrels (bbl).

### 3.4 Drilling Cost

Total Drilling Cost = Daily Drilling Cost x Drilling Days

The result uses the currency unit entered by the user. The application does not perform currency conversion.

### 3.5 Hydrostatic Pressure

P = 0.0981 x MW x TVD

Where:

- P = Hydrostatic pressure (bar)
- MW = Mud weight (g/cm3)
- TVD = True vertical depth (m)
- 0.0981 = Conversion factor

The calculation uses TVD rather than measured depth. In a deviated well, measured depth and true vertical depth are not interchangeable.

## 4. Calculation Result Validation

The `validate_calculation_result()` function checks calculation results to ensure they are finite and within the supported numerical range.

The individual calculation functions also validate their inputs.

## 5. Report Generation

### 5.1 build_report()

This function:

1. Validates the supplied well data.
2. Calculates drilling interval.
3. Calculates ROP.
4. Calculates total production.
5. Calculates drilling cost.
6. Calculates hydrostatic pressure.
7. Returns results in a structured Python dictionary.

### 5.2 format_report()

This function converts the structured report into readable text.

The report includes well name, operator, drilling interval, ROP, total production, mud weight, TVD, hydrostatic pressure, drilling cost, and currency code.

## 6. Command-Line Interface

The application provides an interactive command-line interface through the `main()` function.

The user enters well information and numerical inputs when prompted.

- `get_float()` collects and validates floating-point inputs.
- `get_int()` collects whole-number inputs.
- `main()` runs the application and displays the formatted report.

## 7. Python Dependencies and Modules

The source code uses Python standard-library modules:

| Module | Purpose |
|---|---|
| math | Numerical validation and finite-number checks |
| dataclasses | Defining and replacing structured well data |

The core calculation functions do not require an external calculation framework.

## 8. Testing and Quality Assurance

The project includes an automated unit-testing suite using Python's built-in `unittest` framework.

The tests cover:

1. Drilling interval calculations.
2. Rate of penetration.
3. Total production.
4. Drilling cost.
5. Hydrostatic pressure.
6. Measured depth and true vertical depth validation.
7. Input type and numerical validation.
8. NaN, infinity and numerical overflow.
9. Well-data validation and cleaning.
10. Currency-code validation and normalization.
11. Report generation and formatting.
12. Boundary conditions and invalid inputs.

### 8.1 Test Execution

Run the test suite using:

`python -m unittest -v test_calculator_corrected.py`

### 8.2 Previously Recorded Test Results

- Total tests: 84
- Passed: 84
- Failed: 0
- Errors: 0
- Recorded verification date: 20 December 2026
- Environment: Google Colab

Verification note: These results must be confirmed against `test_calculator_corrected.py` by executing that exact file before attributing the results to it.

Automated tests do not constitute certification of engineering accuracy or operational safety.

## 9. Known Limitations

The application uses simplified engineering calculations and assumptions.

It does not currently include:

- Production decline-curve analysis.
- Changing production-rate modelling.
- Reservoir simulation.
- Temperature-adjusted mud density.
- Annular friction pressure calculations.
- Well-control margin calculations.
- Well-survey uncertainty analysis.
- Database integration.
- Live field-data integration.
- Automated engineering approval or operational recommendations.
- Currency conversion.

The hydrostatic pressure calculation is educational and is not a complete operational pressure prognosis.

## 10. Safety and Intended Use

This software is designed for educational purposes and programming demonstrations.

It has not been certified or approved for operational drilling, well-control, production, or safety-critical engineering decisions.

All engineering inputs and results must be independently verified by qualified personnel before real-world application.

## 11. Conclusion

The Petroleum Engineering Calculator demonstrates how Python programming can be applied to basic petroleum engineering calculations.

Its modular structure, validation functions, independent calculation methods, automated tests, and structured report generation provide a foundation for future development.
