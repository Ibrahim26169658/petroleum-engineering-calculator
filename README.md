# Project 01: Petroleum Engineering Calculator

**Author:** Ibrahim Adnan Aminu  
**Field:** Petroleum Engineering + Python  
**Status:** Educational portfolio project

Command-line calculator for basic drilling and production checks. It uses only the Python standard library. It is a learning tool, not certified well-engineering software.

## Features

- **Drilling interval.** Final measured depth minus initial measured depth, in metres.
- **Rate of penetration (ROP).** Drilled interval divided by drilling time, in m/hr.
- **Total production.** Daily oil rate times a whole number of production days, in barrels (bbl). The rate is assumed constant.
- **Drilling cost.** Daily drilling cost times drilling days. The result stays in the same currency units you enter. The program does not convert currency.
- **Hydrostatic pressure.** Uses true vertical depth, not measured depth:

  `P = 0.0981 × MW × TVD`

  - `P` is hydrostatic pressure in bar.
  - `MW` is mud weight in g/cm³.
  - `TVD` is true vertical depth in metres.
  - `0.0981` converts g/cm³ and metres to bar.

  In a deviated well, TVD is entered separately and is not taken from measured depth.
- **Input validation and error handling.** Blank names, non-numbers, booleans, NaN, infinity, and physically invalid depths, mud weight, time, production, and cost are rejected with `ValueError` before a report is built. The interactive program prints the error and does not crash on a bad line of numeric input.

## Units

| Result | Unit |
|---|---|
| Drilling interval | m (measured depth) |
| Rate of penetration | m/hr |
| Total production | bbl |
| Mud weight | g/cm³ |
| True vertical depth | m |
| Hydrostatic pressure | bar |
| Drilling cost | currency units of the daily cost you enter |

## Run

From this project folder:

```bash
python calculator.py
```

Prompts ask for measured depths, then for TVD separately.

## Example

Deviated-well inputs:

- Well: Taura-1
- Operator: DrillDoc Energy
- Initial measured depth: 2500 m
- Final measured depth: 3000 m
- Drilling time: 20 hours
- Daily production: 850 bbl/day
- Production days: 30
- Mud weight: 1.25 g/cm³
- True vertical depth: 2400 m
- Daily drilling cost: 500000
- Drilling days: 4

`P = 0.0981 × 1.25 × 2400 = 294.30 bar`. Using the 3000 m measured depth instead would wrongly give 367.875 bar.

```text
PETROLEUM ENGINEERING CALCULATION REPORT
========================================
Well: Taura-1
Operator: DrillDoc Energy
Drilling interval: 500.00 m
Rate of penetration (ROP): 25.00 m/hr
Total production: 25500.00 bbl
Mud weight: 1.25 g/cm³
True vertical depth (TVD): 2400.00 m
Hydrostatic pressure: 294.30 bar
Total drilling cost: 2,000,000.00
========================================
Educational calculations only; verify all engineering data independently.
```

A vertical well can still have TVD equal to measured depth. That equality is an input choice, not an assumption in the calculation.

## Input validation and error handling

Rejected before calculation:

- Empty well name or operator.
- Values that are not real numbers, including text, `None`, and booleans (`True` / `False` are not accepted as 1 / 0).
- `NaN`, positive infinity, and negative infinity.
- Negative initial measured depth.
- Final measured depth less than or equal to the initial measured depth.
- Drilling time less than or equal to zero.
- Negative daily production, or a production-day count that is not a whole number.
- Mud weight less than or equal to zero.
- Negative TVD.
- TVD greater than the final measured depth.
- Negative daily drilling cost or negative drilling days.

Interactive numeric entry asks again after an invalid value. `build_report()` raises `ValueError`, which `main()` prints as `Input error: ...`.

## Automated testing

Tests use Python's `unittest` and do not need extra packages.

```bash
python -m unittest -v test_calculator
```

Current result from a full run of that command: **48 tests, 48 passed, 0 failed, 0 errors.**

Covered behaviour includes the five calculations, report text, invalid numbers, `NaN`, both infinities, booleans, invalid mud weight, invalid TVD, and a deviated well where TVD is not the measured depth.

The screenshots below are from earlier Colab runs. They do not show this 48-test run.

## Project report

[View or download the Project 01 PDF report](Project_01_Petroleum_Engineering_Calculator_Report.pdf)

## Demo screenshots

### 1. Taura-1 calculation report

![Taura-1 calculation report](screenshots/415b2a6d-0ddf-4074-b294-d3b0909fb243.jpeg)

### 2. Earlier automated-test run

![Earlier unit-test run](screenshots/85488d21-c6fd-4758-b597-4484ef13d6ee.jpeg)

### 3. Input validation

![Validation error for negative drilling days](screenshots/IMG_3485.png)

When drilling days are negative, the program raises `ValueError` with: `Daily cost and drilling days cannot be negative.`

## Limitations and safety

This is a learning project. It assumes a constant daily production rate and a constant hydrostatic gradient of 0.0981 bar/(g/cm³·m). It does not model pressure loss, temperature, compressibility, surge and swab, well control, decline curves, or survey uncertainty. Check every input, unit, and result with a qualified engineer before any field use.
