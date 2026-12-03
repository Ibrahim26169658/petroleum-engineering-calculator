# Technical Documentation

## 1. Engineering Equations

1. Drilling interval (m) = final measured depth (m) - initial measured depth (m).
2. Rate of penetration (m/hr) = drilling interval (m) / drilling time (hr).
3. Total production (bbl) = daily production (bbl/day) * production days (day).
4. Drilling cost = daily drilling cost * drilling days.
5. Hydrostatic pressure (bar) = 0.0981 * mud weight (g/cm3) * true vertical depth (m).

### Engineering Notes

- Drilling interval uses measured depth (MD).
- Hydrostatic pressure uses true vertical depth (TVD), not MD.
- TVD is an independent input and cannot be negative or exceed final MD.
- Hydrostatic pressure assumes a static fluid column and constant mud density.
- Drilling cost uses the currency code supplied by the user.

## 2. Currency Handling

The default currency code is NGN (Nigerian naira).

Users may supply another three-letter alphabetic currency code, such as USD or GBP. Lowercase codes are normalized to uppercase.

The program checks the three-letter format but does not verify membership in the official ISO 4217 currency registry.

## 3. Software Design

The application separates:

- Input validation
- Engineering calculation functions
- Report generation
- Command-line interface

WellData groups the well inputs in a dataclass.

The calculation functions can be tested independently. build_report() combines the calculation results into a structured report.

## 4. Input Validation

The program rejects:

- Inputs that are not WellData objects.
- Blank or non-text well names and operator names.
- Non-numeric values, booleans, NaN and infinity.
- Negative initial measured depth.
- Final measured depth that is not greater than initial measured depth.
- Non-positive drilling time.
- Negative production rate or production days.
- Production-day values that are not whole numbers.
- Mud weight that is not greater than zero.
- Negative TVD or TVD greater than final measured depth.
- Negative drilling cost or drilling days.
- Invalid currency-code formats.

## 5. Known Limitations and Safety

This is an educational software prototype.

It does not model:

- Changing production rates or decline curves.
- Reservoir behaviour.
- Temperature-adjusted fluid density.
- Annular friction and dynamic pressure losses.
- Surge and swab effects.
- Well-control margins.
- Survey uncertainty.
- Database storage or live field-data integration.

The hydrostatic pressure result is an educational static-gradient calculation, not an operational pressure prognosis.

All inputs, units and results must be independently checked by a qualified petroleum engineer before any engineering application. The software is not approved for operational decisions.
