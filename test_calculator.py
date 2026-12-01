import unittest

from calculator import (
    WellData,
    validate_well_data,
    calculate_drilling_interval,
    calculate_rop,
    calculate_total_production,
    build_report,
    calculate_drilling_cost,
)


class TestPetroleumCalculator(unittest.TestCase):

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
        data = WellData("", "DrillDoc Energy", 2500, 3000, 20, 850, 30, 1.25)
        with self.assertRaises(ValueError):
            validate_well_data(data)

    def test_negative_drilling_time_rejected(self):
        data = WellData("Taura-1", "DrillDoc Energy", 2500, 3000, -2, 850, 30, 1.25)
        with self.assertRaises(ValueError):
            validate_well_data(data)

    def test_report_values(self):
        data = WellData("Taura-1", "DrillDoc Energy", 2500, 3000, 20, 850, 30, 1.25)
        report = build_report(data)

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

if __name__ == "__main__":
    unittest.main()
