# Technical Documentation

## Equations
1. Drilling interval (m) = final measured depth (m) - initial measured depth (m).
2. Rate of penetration (m/hr) = drilling interval (m) / drilling time (hr).
3. Cumulative production (bbl) = daily production (bbl/day) x production days (day).

## Design
The application separates input validation, calculation functions, report generation, and the command-line interface. `WellData` groups the well inputs in a dataclass. The calculations are independently testable.

## Validation
The program rejects blank well/operator names, negative initial depth, final depth not greater than initial depth, non-positive drilling time, negative production values/days, and non-positive mud weight.

## Known limitations
The prototype uses simplified assumptions and does not model changing production, decline curves, reservoir behaviour, drilling hydraulics, pressure, uncertainty, databases, or field data integration. It is not approved for operational decisions.
