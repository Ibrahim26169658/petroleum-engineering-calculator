
import unittest
import math

from calculator import (
    WellData,
    validate_well_data,
    calculate_drilling_interval,
    calculate_rop,
    calculate_total_production,
    calculate_drilling_cost,
    build_report,
    format_report,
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


if __name__ == "__main__":
    unittest.main()

