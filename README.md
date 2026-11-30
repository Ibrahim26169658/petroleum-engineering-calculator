# Project 01: Petroleum Engineering Calculator

**Author:** Ibrahim Adnan Aminu  
**Field:** Petroleum Engineering + Python  
**Status:** Educational 
## Features
- Calculates drilled interval (final depth - initial depth).
- Calculates rate of penetration (drilled interval / drilling time).
- Calculates cumulative production (daily production x number of days).
- - Calculates estimated drilling cost using daily cost × drilling days.
- Validates important inputs and produces a text report.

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

[View or Download the Final Project 01 PDF Report](reports/Project_01_Petroleum_Engineering_Calculator_Report.pdf)
