import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'south_asia_wdi_2000_2024.csv'
COUNTRIES = {'Bangladesh', 'India', 'Nepal', 'Pakistan', 'Sri Lanka'}
YEARS = set(range(2000, 2025))


class DatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with DATA.open(newline='', encoding='utf-8') as data_file:
            cls.rows = list(csv.DictReader(data_file))

    def test_country_year_panel_is_complete_and_unique(self):
        expected_pairs = {(country, year) for country in COUNTRIES for year in YEARS}
        actual_pairs = {
            (row['country'], int(row['year']))
            for row in self.rows
        }

        self.assertEqual(len(self.rows), 125)
        self.assertEqual(actual_pairs, expected_pairs)
        self.assertEqual(len(actual_pairs), len(self.rows))

    def test_indicator_values_are_present_and_in_range(self):
        for row in self.rows:
            gdp_per_capita = float(row['gdp_pc_2015_usd'])
            life_expectancy = float(row['life_expectancy_years'])

            self.assertGreater(gdp_per_capita, 0)
            self.assertGreaterEqual(life_expectancy, 0)
            self.assertLessEqual(life_expectancy, 120)


if __name__ == '__main__':
    unittest.main()
