import unittest
from main import calculate_actual_pay

class TestRosterPayroll(unittest.TestCase):

    def test_calculate_actual_pay_active(self):
        player_active = {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        }
        expected_salary = 5000.0
        actual_salary = calculate_actual_pay(player_active)
        self.assertEqual(actual_salary, expected_salary)

    def test_calculate_actual_pay_benched(self):
        player_benched = {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
        expected_salary = 3000.0
        actual_salary = calculate_actual_pay(player_benched)
        self.assertEqual(actual_salary, expected_salary)

if __name__ == "__main__":
    unittest.main()