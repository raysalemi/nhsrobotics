import unittest
import sys
import os

# Add the nhs_lib to the path so we can import nhs_robotics
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'nhs_lib')))

from nhs_robotics import get_closest_distance

class TestNHSRobotics(unittest.TestCase):

    def test_get_closest_distance_all_valid(self):
        self.assertEqual(get_closest_distance(10, 20, 5, 15, 25), 5)

    def test_get_closest_distance_with_negatives(self):
        self.assertEqual(get_closest_distance(-1, -10, 5, 15, 25), 5)

    def test_get_closest_distance_with_zeros(self):
        self.assertEqual(get_closest_distance(0, 0, 5, 0, 0), 5)

    def test_get_closest_distance_all_invalid(self):
        self.assertEqual(get_closest_distance(-1, 0, -5, -10, 0), 999)

    def test_get_closest_distance_first_is_closest(self):
        self.assertEqual(get_closest_distance(1, 2, 3, 4, 5), 1)

    def test_get_closest_distance_last_is_closest(self):
        self.assertEqual(get_closest_distance(5, 4, 3, 2, 1), 1)

if __name__ == '__main__':
    unittest.main()
