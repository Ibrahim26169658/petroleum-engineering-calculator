
import math
import unittest

from calculator import (
    WellData,
    build_report,
    calculate_drilling_cost,
    calculate_drilling_interval,
    calculate_hydrostatic_pressure,
    calculate_rop,
    calculate_total_production,
    format_report,
    validate_well_data,
)


class TestPetroleumCalculator(unittest.TestCase):

    def make_well(self, **kwargs):
        values = {
            "well_name": "Taura-1",
            "operator": "DrillDoc Energy",
            "initial_depth_m": 2500,
            "final_depth_m": 3000,
            "drilling_time_hr": 20,
            "daily_production_bbl": 850,
            "production_days": 30,
            "mud_weight_g_cm3": 1.25,
            "tvd_m": 3000,
            "daily_drilling_cost": 500000,
            "drilling_days": 4,
        }
        values.update(kwargs)
        return WellData(**values)

    def test_drilling_interval(self):
        self.assertEqual(calculate_drilling_interval(2500, 3000), 500)

    def test_rop(self):
        self.assertEqual(calculate_rop(500, 20), 25)

    def test_total_production(self):
        self.assertEqual(calculate_total_production(850, 30), 25500)

    def test_zero_drilling_time_rejected(self):
        with self.assertRaises(ValueError):
            calculate_rop(500, 0)

    def test_reversed_depths_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_interval(3000, 2500)

    def test_negative_production_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total_production(-10, 5)

    def test_empty_well_name_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(well_name=""))

    def test_negative_drilling_time_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(drilling_time_hr=-2))

    def test_report_values(self):
        report = build_report(self.make_well())

        self.assertEqual(report["drilling_interval_m"], 500)
        self.assertEqual(report["rop_m_hr"], 25)
        self.assertEqual(report["total_production_bbl"], 25500)

    def test_drilling_cost(self):
        self.assertEqual(calculate_drilling_cost(500000, 4), 2_000_000)

    def test_negative_cost_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(-500000, 4)

    def test_negative_days_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(500000, -2)

    def test_nan_rejected(self):
        with self.assertRaises(ValueError):
            calculate_rop(math.nan, 20)

    def test_positive_infinity_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_interval(2500, math.inf)

    def test_negative_infinity_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total_production(850, -math.inf)

    def test_nan_drilling_cost_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(math.nan, 4)

    def test_infinite_drilling_days_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(500000, math.inf)

    def test_invalid_operator_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(operator=""))

    def test_nan_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(initial_depth_m=math.nan))

    def test_drilling_cost_in_report(self):
        report = build_report(self.make_well())
        self.assertEqual(report["drilling_cost"], 2_000_000)

    def test_drilling_cost_in_formatted_report(self):
        report = build_report(self.make_well())
        formatted = format_report(report)

        self.assertIn("2,000,000.00", formatted)
        self.assertIn("Total drilling cost", formatted)

    def test_hydrostatic_pressure(self):
        # P = 0.0981 × 1.25 g/cm³ × 3000 m TVD = 367.875 bar
        pressure = calculate_hydrostatic_pressure(1.25, 3000)
        self.assertAlmostEqual(pressure, 367.875, places=3)

    def test_hydrostatic_pressure_zero_mud_weight_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(0, 3000)

    def test_hydrostatic_pressure_in_report(self):
        report = build_report(self.make_well())
        self.assertAlmostEqual(
            report["hydrostatic_pressure_bar"], 367.875, places=3
        )

    def test_invalid_string_input_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_interval("2500", 3000)

    def test_none_input_rejected(self):
        with self.assertRaises(ValueError):
            calculate_rop(None, 20)

    def test_bool_interval_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_interval(True, 3000)

    def test_bool_drilling_time_rejected(self):
        with self.assertRaises(ValueError):
            calculate_rop(500, False)

    def test_bool_production_days_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total_production(850, True)

    def test_bool_drilling_cost_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(True, 4)

    def test_bool_drilling_days_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(500000, False)

    def test_bool_mud_weight_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(True, 3000)

    def test_bool_tvd_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(1.25, False)

    def test_nan_mud_weight_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(math.nan, 3000)

    def test_positive_infinity_mud_weight_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(math.inf, 3000)

    def test_negative_infinity_mud_weight_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(-math.inf, 3000)

    def test_nan_tvd_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(1.25, math.nan)

    def test_positive_infinity_tvd_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(1.25, math.inf)

    def test_negative_infinity_tvd_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(1.25, -math.inf)

    def test_negative_tvd_rejected(self):
        with self.assertRaisesRegex(ValueError, "True vertical depth"):
            calculate_hydrostatic_pressure(1.25, -1)

    def test_negative_mud_weight_rejected(self):
        with self.assertRaisesRegex(ValueError, "Mud weight"):
            calculate_hydrostatic_pressure(-1.25, 3000)

    def test_zero_tvd_is_zero_pressure(self):
        self.assertEqual(calculate_hydrostatic_pressure(1.25, 0), 0.0)

    def test_deviated_well_uses_tvd_not_measured_depth(self):
        # Measured depth is 3000 m. TVD is 2400 m.
        # P = 0.0981 × 1.25 × 2400 = 294.3 bar.
        well = self.make_well(tvd_m=2400)
        report = build_report(well)
        expected = 0.0981 * 1.25 * 2400

        self.assertAlmostEqual(
            report["hydrostatic_pressure_bar"], expected, places=6
        )
        self.assertAlmostEqual(
            report["hydrostatic_pressure_bar"], 294.3, places=3
        )
        self.assertEqual(report["true_vertical_depth_m"], 2400)
        self.assertNotAlmostEqual(
            report["hydrostatic_pressure_bar"], 367.875, places=3
        )

    def test_tvd_exceeding_measured_depth_rejected(self):
        with self.assertRaisesRegex(
            ValueError, "cannot exceed final measured depth"
        ):
            validate_well_data(
                self.make_well(final_depth_m=3000, tvd_m=3000.1)
            )

    def test_negative_tvd_in_well_data_rejected(self):
        with self.assertRaisesRegex(ValueError, "True vertical depth"):
            validate_well_data(self.make_well(tvd_m=-5))

    def test_invalid_mud_weight_in_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(mud_weight_g_cm3=0))
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(mud_weight_g_cm3=-0.5))
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(mud_weight_g_cm3=math.nan))
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(mud_weight_g_cm3=math.inf))
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(mud_weight_g_cm3=True))

    def test_non_numeric_well_inputs_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(tvd_m="2400"))
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(mud_weight_g_cm3=None))
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(initial_depth_m="2500"))
        with self.assertRaises(ValueError):
            calculate_total_production("850", 30)

    def test_report_includes_tvd_label_and_units(self):
        report = build_report(self.make_well(tvd_m=2400))
        formatted = format_report(report)
        pressure = report["hydrostatic_pressure_bar"]

        self.assertIn("True vertical depth (TVD): 2400.00 m", formatted)
        self.assertIn(f"Hydrostatic pressure: {pressure:.2f} bar", formatted)
        self.assertIn("g/cm³", formatted)
        self.assertAlmostEqual(pressure, 294.3, places=3)

    def test_none_well_name_rejected(self):
        with self.assertRaisesRegex(ValueError, "Well name must be text"):
            validate_well_data(self.make_well(well_name=None))

    def test_numeric_well_name_rejected(self):
        with self.assertRaisesRegex(ValueError, "Well name must be text"):
            validate_well_data(self.make_well(well_name=123))

    def test_none_operator_rejected(self):
        with self.assertRaisesRegex(ValueError, "Operator must be text"):
            validate_well_data(self.make_well(operator=None))

    def test_numeric_operator_rejected(self):
        with self.assertRaisesRegex(ValueError, "Operator must be text"):
            validate_well_data(self.make_well(operator=123))

    def test_none_well_data_object_rejected(self):
        with self.assertRaisesRegex(
            ValueError, "Input must be a WellData object"
        ):
            validate_well_data(None)

    def test_invalid_well_data_object_rejected(self):
        with self.assertRaisesRegex(
            ValueError, "Input must be a WellData object"
        ):
            validate_well_data({"well_name": "Taura-1"})

    def test_default_currency_is_ngn(self):
        well = self.make_well()
        self.assertEqual(well.currency_code, "NGN")

    def test_usd_currency_accepted(self):
        well = self.make_well(currency_code="USD")
        validated = validate_well_data(well)

        self.assertEqual(validated.currency_code, "USD")
        self.assertEqual(well.currency_code, "USD")

    def test_lowercase_currency_normalized(self):
        well = self.make_well(currency_code="usd")
        validated = validate_well_data(well)

        self.assertEqual(validated.currency_code, "USD")
        self.assertEqual(well.currency_code, "usd")

    def test_invalid_currency_name_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(currency_code="Naira"))

    def test_numeric_currency_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(currency_code=123))

    def test_currency_in_report(self):
        report = build_report(self.make_well(currency_code="USD"))
        self.assertEqual(report["currency_code"], "USD")

    def test_currency_in_formatted_report(self):
        report = build_report(self.make_well(currency_code="USD"))
        formatted = format_report(report)
        self.assertIn("Total drilling cost (USD)", formatted)

    def test_validate_well_data_returns_cleaned_copy(self):
        well = self.make_well(
            well_name="  Taura-1  ",
            operator="  DrillDoc Energy  ",
            currency_code="ngn",
        )

        validated = validate_well_data(well)

        self.assertIsNot(validated, well)
        self.assertEqual(validated.well_name, "Taura-1")
        self.assertEqual(validated.operator, "DrillDoc Energy")
        self.assertEqual(validated.currency_code, "NGN")

    def test_validate_well_data_does_not_mutate_original(self):
        well = self.make_well(
            well_name="  Taura-1  ",
            operator="  DrillDoc Energy  ",
            currency_code="usd",
        )

        validate_well_data(well)

        self.assertEqual(well.well_name, "  Taura-1  ")
        self.assertEqual(well.operator, "  DrillDoc Energy  ")
        self.assertEqual(well.currency_code, "usd")

    def test_extremely_large_integer_rejected(self):
        with self.assertRaises(ValueError):
            calculate_rop(10**10000, 20)

    def test_rop_overflow_rejected(self):
        with self.assertRaises(ValueError):
            calculate_rop(1e308, 1e-308)

    def test_total_production_overflow_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total_production(1e308, 10**100)

    def test_drilling_cost_overflow_rejected(self):
        with self.assertRaises(ValueError):
            calculate_drilling_cost(1e308, 10)

    def test_hydrostatic_pressure_overflow_rejected(self):
        with self.assertRaises(ValueError):
            calculate_hydrostatic_pressure(1e308, 1e308)


    # Additional validation and boundary tests
    def test_negative_initial_depth_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(initial_depth_m=-1))

    def test_final_depth_equal_to_initial_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(
                self.make_well(initial_depth_m=2500, final_depth_m=2500)
            )

    def test_negative_daily_production_in_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(daily_production_bbl=-1))

    def test_negative_production_days_in_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(production_days=-1))

    def test_non_integer_production_days_in_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(production_days=2.5))

    def test_negative_daily_drilling_cost_in_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(daily_drilling_cost=-1))

    def test_negative_drilling_days_in_well_data_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(drilling_days=-1))

    def test_zero_daily_production_is_accepted(self):
        self.assertEqual(calculate_total_production(0, 30), 0)

    def test_zero_production_days_is_accepted(self):
        self.assertEqual(calculate_total_production(850, 0), 0)

    def test_zero_drilling_cost_is_accepted(self):
        self.assertEqual(calculate_drilling_cost(0, 4), 0)

    def test_zero_drilling_days_is_accepted(self):
        self.assertEqual(calculate_drilling_cost(500000, 0), 0)

    def test_currency_code_must_have_three_letters(self):
        for currency in ("US", "USDD", "N1N"):
            with self.subTest(currency=currency):
                with self.assertRaises(ValueError):
                    validate_well_data(
                        self.make_well(currency_code=currency)
                    )

    def test_currency_code_must_use_ascii_letters(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(currency_code="ＮＧＮ"))

    def test_whitespace_only_well_name_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(well_name="   "))

    def test_whitespace_only_operator_rejected(self):
        with self.assertRaises(ValueError):
            validate_well_data(self.make_well(operator="   "))

    def test_report_uses_validated_cleaned_well_data(self):
        well = self.make_well(
            well_name="  Taura-1  ",
            operator="  KADAB Energy Group  ",
            currency_code="ngn",
        )
        report = build_report(well)
        self.assertEqual(report["well_name"], "Taura-1")
        self.assertEqual(report["operator"], "KADAB Energy Group")
        self.assertEqual(report["currency_code"], "NGN")


if __name__ == "__main__":
    unittest.main()
