# Project 01: Petroleum Engineering Calculator

**Author:** Ibrahim Adnan Aminu  
**Field:** Petroleum Engineering + Python  
**Status:** Completed learning project (v1.0)
## Features
- Calculates drilled interval (final depth - initial depth).
- Calculates rate of penetration (drilled interval / drilling time).
- Calculates cumulative production (daily production x number of days).
 - Calculates estimated drilling cost using daily cost × drilling days.
  - Includes a validated drilling cost function (daily cost x drilling days); it is not yet part of the interactive report.

## Run
From this project folder:
```bash
python calculator.py
```

## Run tests
```bash
python -m unittest test_calculator -v
```

## Sample input
- Well: Taura-1
- Operator: DrillDoc Energy
- Initial depth: 2500 m
- Final depth: 3000 m
- Drilling time: 20 hours
- Daily production: 850 bbl/day
- Production days: 30
- Mud weight: 1.25 g/cm3

Expected outputs: interval = 500 m; ROP = 25 m/hr; cumulative production = 25,500 bbl.

## Limitations and safety
This is a learning project, not certified operational engineering software. It assumes a constant daily production rate. Mud weight is recorded but is not used for hydraulic or well-control calculations. Validate inputs, units, assumptions, and results with qualified engineering review before any real-world use.

## Project Report

[View or Download the Final Project 01 PDF Report](Project_01_Petroleum_Engineering_Calculator_Report.pdf)

## Demo screenshots

### 1. Taura-1 calculation report
![Taura-1 calculation report](screenshots/415b2a6d-0ddf-4074-b294-d3b0909fb243.jpeg)

### 2. Automated tests: 12 passed
![12 unit tests passing](screenshots/85488d21-c6fd-4758-b597-4484ef13d6ee.jpeg)

### 3. Input validation
![Validation error for negative drilling days](screenshots/IMG_3485.png)

When drilling days are negative, the program raises a ValueError with the message: `Daily cost and drilling days cannot be negative.`

All screenshots were taken in Google Colab.


## Automated Testing

The Petroleum Engineering Calculator uses Python's unittest framework.

### Test Results

| Metric | Result |
|---|---:|
| Total Tests | 21 |
| Passed | 21 |
| Failed | 0 |
| Errors | 0 |

**Status: ALL 21 AUTOMATED TESTS PASSED.**

### Run Tests

```bash
python -m unittest -v test_calculator
```
