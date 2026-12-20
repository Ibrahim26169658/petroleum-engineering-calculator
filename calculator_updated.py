"""Educational Petroleum Engineering Calculator.

This program demonstrates basic drilling and production calculations.
It is an educational prototype, not certified operational engineering software.
"""

import math
from dataclasses import dataclass, replace

# P (bar) = 0.0981 × MW (g/cm³) × TVD (m)
HYDROSTATIC_PRESSURE_FACTOR = 0.0981


@dataclass
class WellData:
    well_name: str
    operator: str
    initial_depth_m: float
    final_depth_m: float
    drilling_time_hr: float
    daily_production_bbl: float
    production_days: int
    mud_weight_g_cm3: float
    tvd_m: float
    daily_drilling_cost: float = 0.0
    drilling_days: float = 0.0
    currency_code: str = "NGN"


def validate_finite(*values: float) -> None:
    """Reject non-numeric, non-finite and out-of-range values."""
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("All numerical inputs must be valid numbers.")

        try:
            finite = math.isfinite(value)
        except OverflowError:
            finite = False

        if not finite:
            raise ValueError(
                "NaN, infinity, and numbers outside the supported range "
                "are not allowed."
            )


def validate_calculation_result(
    value: float, calculation_name: str
) -> float:
    """Reject calculation results outside the supported numeric range."""
    try:
        finite = math.isfinite(value)
    except OverflowError:
        finite = False

    if not finite:
        raise ValueError(
            f"{calculation_name} result is outside the supported numeric range."
        )

    return value


def validate_well_data(data: WellData) -> WellData:
    """Validate well data and return a cleaned copy without mutating the input."""
    if not isinstance(data, WellData):
        raise ValueError("Input must be a WellData object.")

    if not isinstance(data.well_name, str):
        raise ValueError("Well name must be text.")

    if not data.well_name.strip():
        raise ValueError("Well name cannot be empty.")

    if not isinstance(data.operator, str):
        raise ValueError("Operator must be text.")

    if not data.operator.strip():
        raise ValueError("Operator cannot be empty.")

    if not isinstance(data.currency_code, str):
        raise ValueError("Currency code must be text.")

    currency_code = data.currency_code.strip().upper()

    if (
        len(currency_code) != 3
        or not currency_code.isascii()
        or not currency_code.isalpha()
    ):
        raise ValueError(
            "Currency code must contain three letters, such as NGN or USD."
        )

    validate_finite(
        data.initial_depth_m,
        data.final_depth_m,
        data.drilling_time_hr,
        data.daily_production_bbl,
        data.production_days,
        data.mud_weight_g_cm3,
        data.tvd_m,
        data.daily_drilling_cost,
        data.drilling_days,
    )

    if data.initial_depth_m < 0:
        raise ValueError("Initial depth cannot be negative.")

    if data.final_depth_m <= data.initial_depth_m:
        raise ValueError("Final depth must be greater than initial depth.")

    if data.drilling_time_hr <= 0:
        raise ValueError("Drilling time must be greater than zero.")

    if data.daily_production_bbl < 0:
        raise ValueError("Daily production cannot be negative.")

    if isinstance(data.production_days, bool) or not isinstance(
        data.production_days, int
    ):
        raise ValueError("Production days must be a whole number.")

    if data.production_days < 0:
        raise ValueError("Production days cannot be negative.")

    if data.mud_weight_g_cm3 <= 0:
        raise ValueError("Mud weight must be greater than zero.")

    if data.tvd_m < 0:
        raise ValueError("True vertical depth (TVD) cannot be negative.")

    if data.tvd_m > data.final_depth_m:
        raise ValueError(
            "True vertical depth (TVD) cannot exceed final measured depth."
        )

    if data.daily_drilling_cost < 0:
        raise ValueError("Daily drilling cost cannot be negative.")

    if data.drilling_days < 0:
        raise ValueError("Drilling days cannot be negative.")

    return replace(
        data,
        well_name=data.well_name.strip(),
        operator=data.operator.strip(),
        currency_code=currency_code,
    )


def calculate_drilling_interval(
    initial_depth_m: float, final_depth_m: float
) -> float:
    validate_finite(initial_depth_m, final_depth_m)

    if initial_depth_m < 0 or final_depth_m <= initial_depth_m:
        raise ValueError("Check the entered depths.")

    result = final_depth_m - initial_depth_m
    return validate_calculation_result(result, "Drilling interval")


def calculate_rop(interval_m: float, drilling_time_hr: float) -> float:
    validate_finite(interval_m, drilling_time_hr)

    if interval_m < 0 or drilling_time_hr <= 0:
        raise ValueError("Interval must be non-negative and time must be positive.")

    result = interval_m / drilling_time_hr
    return validate_calculation_result(result, "ROP")


def calculate_total_production(daily_rate_bbl: float, days: int) -> float:
    validate_finite(daily_rate_bbl, days)

    if daily_rate_bbl < 0 or days < 0:
        raise ValueError("Production rate and days cannot be negative.")

    if isinstance(days, bool) or not isinstance(days, int):
        raise ValueError("Production days must be a whole number.")

    result = daily_rate_bbl * days
    return validate_calculation_result(result, "Total production")


def calculate_drilling_cost(
    daily_cost: float, drilling_days: float
) -> float:
    validate_finite(daily_cost, drilling_days)

    if daily_cost < 0 or drilling_days < 0:
        raise ValueError("Daily cost and drilling days cannot be negative.")

    result = daily_cost * drilling_days
    return validate_calculation_result(result, "Drilling cost")


def calculate_hydrostatic_pressure(
    mud_weight_g_cm3: float, tvd_m: float
) -> float:
    """Return hydrostatic pressure in bar.

    P = 0.0981 × MW × TVD

    MW is mud weight in g/cm³. TVD is true vertical depth in metres.
    Measured depth is not a substitute for TVD in a deviated well.
    """
    validate_finite(mud_weight_g_cm3, tvd_m)

    if mud_weight_g_cm3 <= 0:
        raise ValueError("Mud weight must be greater than zero.")

    if tvd_m < 0:
        raise ValueError("True vertical depth (TVD) cannot be negative.")

    result = HYDROSTATIC_PRESSURE_FACTOR * mud_weight_g_cm3 * tvd_m
    return validate_calculation_result(result, "Hydrostatic pressure")


def build_report(data: WellData) -> dict:
    """Build a report using validated and cleaned well data."""
    data = validate_well_data(data)

    interval = calculate_drilling_interval(
        data.initial_depth_m, data.final_depth_m
    )
    rop = calculate_rop(interval, data.drilling_time_hr)
    total = calculate_total_production(
        data.daily_production_bbl, data.production_days
    )
    drilling_cost = calculate_drilling_cost(
        data.daily_drilling_cost, data.drilling_days
    )
    hydrostatic_pressure = calculate_hydrostatic_pressure(
        data.mud_weight_g_cm3, data.tvd_m
    )

    return {
        "well_name": data.well_name,
        "operator": data.operator,
        "currency_code": data.currency_code,
        "drilling_interval_m": interval,
        "rop_m_hr": rop,
        "total_production_bbl": total,
        "mud_weight_g_cm3": data.mud_weight_g_cm3,
        "true_vertical_depth_m": data.tvd_m,
        "hydrostatic_pressure_bar": hydrostatic_pressure,
        "drilling_cost": drilling_cost,
    }


def format_report(report: dict) -> str:
    """Format a calculation report for display."""
    return (
        "\nPETROLEUM ENGINEERING CALCULATION REPORT\n"
        "========================================\n"
        f"Well: {report['well_name']}\n"
        f"Operator: {report['operator']}\n"
        f"Drilling interval: {report['drilling_interval_m']:.2f} m\n"
        f"Rate of penetration (ROP): {report['rop_m_hr']:.2f} m/hr\n"
        f"Total production: {report['total_production_bbl']:.2f} bbl\n"
        f"Mud weight: {report['mud_weight_g_cm3']:.2f} g/cm³\n"
        f"True vertical depth (TVD): {report['true_vertical_depth_m']:.2f} m\n"
        f"Hydrostatic pressure: "
        f"{report['hydrostatic_pressure_bar']:.2f} bar\n"
        f"Total drilling cost ({report['currency_code']}): "
        f"{report['drilling_cost']:,.2f} {report['currency_code']}\n"
        "========================================\n"
        "Educational calculations only; verify all engineering data independently.\n"
    )


def get_text(prompt: str, field_name: str) -> str:
    """Prompt until non-empty text is supplied."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(f"{field_name} cannot be empty. Please try again.")


def get_float(prompt: str) -> float:
    """Prompt until a finite floating-point number is supplied."""
    while True:
        try:
            value = float(input(prompt))
            validate_finite(value)
            return value
        except ValueError as exc:
            print(f"Invalid input: {exc}")


def get_int(prompt: str) -> int:
    """Prompt until a whole number is supplied."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Please enter a valid whole number.")


def main() -> None:
    print("PETROLEUM ENGINEERING CALCULATOR")
    print("--------------------------------")

    try:
        well_name = get_text("Well name: ", "Well name")
        operator = get_text("Operator: ", "Operator")

        currency_code = input("Currency code [NGN]: ").strip() or "NGN"

        data = WellData(
            well_name=well_name,
            operator=operator,
            initial_depth_m=get_float("Initial measured depth (m): "),
            final_depth_m=get_float("Final measured depth (m): "),
            drilling_time_hr=get_float("Drilling time (hours): "),
            daily_production_bbl=get_float("Daily production (bbl/day): "),
            production_days=get_int("Production days: "),
            mud_weight_g_cm3=get_float("Mud weight (g/cm3): "),
            tvd_m=get_float("True vertical depth, TVD (m): "),
            daily_drilling_cost=get_float("Daily drilling cost: "),
            drilling_days=get_float("Drilling days: "),
            currency_code=currency_code,
        )

        validated_data = validate_well_data(data)
        print(format_report(build_report(validated_data)))

    except ValueError as exc:
        print(f"Input error: {exc}")


if __name__ == "__main__":
    main()
