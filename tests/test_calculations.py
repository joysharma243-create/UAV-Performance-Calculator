
import unittest

from src.calculations import (
    calculate_battery_voltage,
    calculate_battery_energy,
    calculate_usable_energy,
    calculate_power,
    calculate_endurance,
    calculate_hover_thrust,
    calculate_thrust_to_weight,
)


class TestUAVCalculations(unittest.TestCase):

    def test_battery_voltage(self):
        self.assertAlmostEqual(
            calculate_battery_voltage(6), 22.2
        )

    def test_battery_energy(self):
        self.assertAlmostEqual(
            calculate_battery_energy(22.2, 10000), 222
        )

    def test_usable_energy(self):
        self.assertAlmostEqual(
            calculate_usable_energy(222, 0.8), 177.6
        )

    def test_power(self):
        self.assertAlmostEqual(
            calculate_power(22.2, 30), 666
        )

    def test_endurance(self):
        self.assertAlmostEqual(
            calculate_endurance(177.6, 666), 16
        )

    def test_hover_thrust(self):
        self.assertAlmostEqual(
            calculate_hover_thrust(2.5, 4), 6.12915625
        )

    def test_thrust_to_weight(self):
        expected = 60 / (2.5 * 9.80665)
        self.assertAlmostEqual(
            calculate_thrust_to_weight(2.5, 60), expected
        )


if __name__ == "__main__":
    unittest.main()
