import unittest
import itertools
import triangle

class TestTriangle(unittest.TestCase): 
    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(2.9, 8.0), 2.9 * 8.0 / 2)

    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(2.9, 12.7, 4.4), 2.9 + 12.7 + 4.4)

    def test_perimeter_order_independent(self):
        sides = (6, 8, 10)
        for switched_sides in itertools.permutations(sides):
            self.assertEqual(triangle.perimeter(*sides), triangle.perimeter(*switched_sides))



