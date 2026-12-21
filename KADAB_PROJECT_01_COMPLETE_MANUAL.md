# KADAB ENERGY GROUP
# PROJECT 01 — PETROLEUM ENGINEERING CALCULATOR
## COMPLETE TECHNICAL USER AND OPERATING MANUAL

Version: 1.0.0
Document type: User and Operating Manual

---

# CHAPTER 1 — INTRODUCTION

Project 01 is a Python-based Petroleum Engineering
Calculator developed under KADAB Energy Group.

The software supports:

1. Drilling interval.
2. Rate of Penetration (ROP).
3. Hydrostatic pressure.
4. Total production.
5. Drilling cost.

It is a supporting engineering tool within our
broader DrillDoc AI development programme.

# CHAPTER 2 — ORIGINAL PROJECT FILES

The original project consists of:

| File | Function |
|---|---|
| calculator.py | Main calculation engine |
| test_calculator.py | Automated tests |
| README.md | Documentation |
| TEST_RESULTS.txt | Historical test evidence |
| pyproject.toml | Installation configuration |
| LICENSE | Software licensing |

Keep all six files together.

Do not replace calculator.py with demonstration code.

# CHAPTER 3 — CREATE THE WORKING ENVIRONMENT

1. Open Safari on your iPhone.
2. Visit https://colab.research.google.com/
3. Sign in.
4. Create a new notebook.
5. Name it KADAB_PROJECT_01.

Google Colab provides the Python environment.

# CHAPTER 4 — UPLOAD THE ORIGINAL PROJECT FILES

Create a new code cell and run:

```python
from google.colab import files

uploaded = files.upload()

print("UPLOADED FILES:")
for filename in uploaded:
    print(filename)
```

Select the six original project files from your
iPhone Files app.

Expected filenames:

calculator.py
test_calculator.py
README.md
TEST_RESULTS.txt
pyproject.toml
LICENSE

IMPORTANT:
The upload code uploads files into the current
Colab session. It does not permanently store them
in your Google Drive.

# CHAPTER 5 — VERIFY ALL SIX FILES

Run:

```python
import os

required_files = [
    "calculator.py",
    "test_calculator.py",
    "README.md",
    "TEST_RESULTS.txt",
    "pyproject.toml",
    "LICENSE"
]

print("PROJECT 01 SOURCE FILE AUDIT")
print("=" * 45)

for filename in required_files:
    if os.path.isfile(filename):
        print("PASS |", filename, "|",
              os.path.getsize(filename), "bytes")
    else:
        print("MISSING |", filename)

missing = [
    f for f in required_files
    if not os.path.isfile(f)
]

if missing:
    raise FileNotFoundError(
        "Missing files: " + ", ".join(missing)
    )

print("ALL SIX ORIGINAL FILES ARE PRESENT")
```

Do not continue until all six files are present.

# CHAPTER 6 — INSTALL PROJECT 01

Run:

```python
%cd /content
!python -m pip install .
```

This installs the package using pyproject.toml.

If pytest is not installed, run:

```python
!python -m pip install pytest
```

# CHAPTER 7 — VERIFY INSTALLATION

Run:

```python
import calculator

print("PROJECT 01 INSTALLATION: PASS")
print("Imported module:")
print(calculator.__file__)
```

The module should load without an import error.

# CHAPTER 8 — INSPECT THE CALCULATION FUNCTIONS

Run:

```python
import inspect
import calculator

functions = [
    "calculate_drilling_interval",
    "calculate_rop",
    "calculate_hydrostatic_pressure",
    "calculate_total_production",
    "calculate_drilling_cost",
    "build_report",
    "format_report",
    "validate_well_data"
]

for name in functions:
    function = getattr(calculator, name, None)

    if function is None:
        print("NOT FOUND:", name)
    else:
        print("\nFUNCTION:", name)
        print(inspect.signature(function))
        print(inspect.getdoc(function))
```

This lets a reviewer inspect the actual function
signatures and documentation.

# CHAPTER 9 — RUN THE ENGINEERING CALCULATIONS

The following example uses illustrative inputs.

Run:

```python
from calculator import (
    calculate_drilling_interval,
    calculate_rop,
    calculate_hydrostatic_pressure,
    calculate_total_production,
    calculate_drilling_cost
)

initial_depth = 1000
final_depth = 2500
drilling_time = 30

mud_weight = 1.20
tvd = 2400

daily_production = 500
production_days = 30

daily_cost = 5000000
drilling_days = 10

interval = calculate_drilling_interval(
    initial_depth, final_depth
)

rop = calculate_rop(
    interval, drilling_time
)

pressure = calculate_hydrostatic_pressure(
    mud_weight, tvd
)

production = calculate_total_production(
    daily_production, production_days
)

cost = calculate_drilling_cost(
    daily_cost, drilling_days
)

print("KADAB ENERGY GROUP")
print("PROJECT 01 CALCULATION REPORT")
print("=" * 45)

print("Drilling interval:", interval, "m")
print("ROP:", rop, "m/hr")
print("Hydrostatic pressure:", pressure, "bar")
print("Total production:", production, "bbl")
print("Drilling cost:", cost)

print("=" * 45)
print("CALCULATION DEMONSTRATION COMPLETED")
```

# CHAPTER 10 — EXPECTED RESULTS

```text
Drilling interval: 1500 m
ROP: 50.0 m/hr
Hydrostatic pressure: 282.528 bar
Total production: 15000 bbl
Drilling cost: 50000000
```

These are illustrative demonstration inputs,
not verified field data.

# CHAPTER 11 — UNDERSTANDING THE FORMULAS

## 11.1 Drilling interval

Drilling interval = Final depth - Initial depth

## 11.2 Rate of Penetration

ROP = Drilling interval / Drilling time

Unit: metres per hour.

## 11.3 Hydrostatic pressure

Pressure (bar) = 0.0981 × Mud weight × TVD

Mud weight: g/cm³.
TVD: metres.

TVD is used, not measured depth (MD).

## 11.4 Total production

Total production = Daily production × Production days

## 11.5 Drilling cost

Drilling cost = Daily cost × Drilling days

# CHAPTER 12 — RUN THE INTERACTIVE CALCULATOR

Run:

```python
!python calculator.py
```

The program should start its command-line interface.

Follow the prompts and enter the requested values.

Do not enter units such as "1000 m" where a
numeric value is expected. Enter 1000 instead.

# CHAPTER 13 — RUN AUTOMATED TESTS

Install pytest if necessary:

```python
!python -m pip install pytest
```

Run:

```python
!python -m pytest -v test_calculator.py
```

Review the test output.

Previously recorded evidence includes:

- 84 passed tests.
- 3 passed subtests.
- Invalid-input rejection checks.
- Independent calculation checks.
- Package installation verification.

These are historical results, not a guarantee that
every new installation will pass. Run the tests again.

# CHAPTER 14 — INDEPENDENT CALCULATION CHECK

Run:

```python
from calculator import (
    calculate_drilling_interval,
    calculate_rop,
    calculate_hydrostatic_pressure,
    calculate_total_production,
    calculate_drilling_cost
)

checks = {
    "Drilling interval":
        calculate_drilling_interval(1000, 2000) == 1000,

    "ROP":
        calculate_rop(1000, 20) == 50,

    "Hydrostatic pressure":
        abs(calculate_hydrostatic_pressure(1.2, 1800)
            - 211.896) < 0.000001,

    "Production":
        calculate_total_production(500, 30) == 15000,

    "Drilling cost":
        calculate_drilling_cost(100000, 10) == 1000000
}

for name, passed in checks.items():
    print(("PASS" if passed else "FAIL"), "|", name)

assert all(checks.values()), "A calculation check failed"

print("ALL INDEPENDENT CHECKS PASSED")
```

This checks the outputs against separately
calculated expected values for the selected examples.

# CHAPTER 15 — TROUBLESHOOTING

## Error: ModuleNotFoundError

Check that calculator.py exists.

Then reinstall:

```python
%cd /content
!python -m pip install .
```

## Error: pytest not found

Run:

```python
!python -m pip install pytest
```

## Error: File not found

Run:

```python
import os
print(os.listdir("/content"))
```

Upload any missing original files.

## Error: Invalid input

Check the value and its expected type.
Do not enter units in numeric fields unless
the program explicitly requests them.

## Colab session reset

Colab may clear files when a runtime is reset.
Upload the original files again and reinstall.

# CHAPTER 16 — GITHUB PUBLICATION

1. Open https://github.com/
2. Sign in to the KADAB Energy Group account
   or the authorised project account.
3. Open the Project 01 repository.
4. Select Add file.
5. Select Upload files.
6. Select the files to upload from your device.
7. Review the file list.
8. Enter a commit message.
9. Select Commit changes.

Suggested commit message:

Update Project 01 operating documentation.

Official GitHub guide:

https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository

Never publish passwords, access tokens, private
customer reports or confidential well data.

# CHAPTER 17 — RUNNING ON A LAPTOP

Install Python:

https://www.python.org/downloads/

Place all original project files in one folder.

Open Command Prompt or Terminal in that folder.

Install:

```bash
python -m pip install .
```

Install testing tools:

```bash
python -m pip install pytest
```

Run the tests:

```bash
python -m pytest -v test_calculator.py
```

Start the calculator:

```bash
python calculator.py
```

The laptop installation uses local Python.
It does not require Google Colab.

# CHAPTER 18 — DEMONSTRATING TO A PETROLEUM ENGINEER

During a technical demonstration:

1. Introduce Project 01.
2. Show the project folder.
3. Show the original source code.
4. Install the software.
5. Enter a new set of inputs.
6. Run the calculations.
7. Explain the formulas and units.
8. Compare results with independent calculations.
9. Run the automated tests.
10. Allow the reviewer to inspect the project.

A reviewer should be able to repeat the demonstration
using the documented files and commands.

# CHAPTER 19 — RELATIONSHIP WITH DRILLDOC AI

Our intended future workflow:

Daily Drilling Report (DDR)
             |
             v
DrillDoc AI
             |
             v
DDR information extraction
and source-page evidence
             |
             v
Project 01 calculation engine
             |
             v
Engineering validation
and human review

IMPORTANT:
Automatic integration between DDR extraction
and Project 01 has not yet been implemented
or verified.

Project 01 is not the entire DrillDoc AI platform.

# CHAPTER 20 — ENGINEERING LIMITATIONS

- Verify units before calculating.
- Confirm input assumptions.
- Verify TVD and mud weight.
- Independently review calculation results.
- Do not treat demonstration data as field data.
- Do not use this educational prototype as the
  sole basis for operational drilling decisions.

# CHAPTER 21 — FINAL RELEASE CHECKLIST

[ ] All six original files are present.
[ ] Package installation succeeds.
[ ] Calculator imports successfully.
[ ] Interactive CLI runs.
[ ] Calculation examples pass.
[ ] Automated tests pass.
[ ] Invalid inputs are rejected.
[ ] Documentation is available.
[ ] Independent software review is completed.
[ ] Independent petroleum engineering review is completed.
[ ] Laptop demonstration is completed.
[ ] Final source archive is preserved.

After the review and demonstration objectives are met,
freeze version 1.0.0 unless a critical correction
is required.

---

KADAB ENERGY GROUP
PROJECT 01 — PETROLEUM ENGINEERING CALCULATOR

END OF COMPLETE TECHNICAL USER MANUAL
