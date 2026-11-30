import unittest
import square


class TestSquare(unittest.TestCase): 
    def test_area_float(self):
        self.assertAlmostEqual(square.area(6.5), 6.5 ** 2)

    def test_perimeter_float(self):
        self.assertAlmostEqual(square.perimeter(6.5), 6.5 * 4)
