# Technical Documentation

## Equations
1. Drilling interval (m) = final measured depth (m) − initial measured depth (m).
2. Rate of penetration (m/hr) = drilling interval (m) / drilling time (hr).
3. Total production (bbl) = daily production (bbl/day) × production days (day).
4. Drilling cost = daily drilling cost × drilling days, in the currency units entered by the user.
5. Hydrostatic pressure (bar) = 0.0981 × mud weight (g/cm³) × true vertical depth (m).

True vertical depth is an independent input. Measured depth is not substituted for TVD. In a vertical well the two values may be equal; in a deviated well they are not. TVD cannot be negative and cannot exceed the final measured depth.

## Design
The application separates input validation, calculation functions, report generation, and the command-line interface. `WellData` groups the well inputs in a dataclass. The calculations are independently testable. `build_report()` calls each calculation once.

## Validation
The program rejects blank well or operator names; non-numeric values, booleans, NaN and infinity; negative initial measured depth; final measured depth that is not greater than the initial measured depth; non-positive drilling time; negative production rate or days; a production-day count that is not a whole number; mud weight that is not greater than zero; negative TVD; TVD greater than final measured depth; and negative drilling cost or drilling days.

## Known limitations
The prototype uses simplified assumptions. It does not model changing production, decline curves, reservoir behaviour, temperature-adjusted density, annular friction, well-control margins, survey uncertainty, databases, or field-data integration. The hydrostatic result is an educational gradient calculation, not an operational pressure prognosis. It is not approved for operational decisions.
