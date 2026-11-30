import unittest
import math
import circle

class TestCircle(unittest.TestCase): 
    def test_area_float(self):
        self.assertAlmostEqual(circle.area(8), math.pi * 8 ** 2)

    def test_perimeter_float(self):
        self.assertAlmostEqual(circle.perimeter(4), 2 * math.pi * 4)

    def test_string_raises(self):
        with self.assertRaises(TypeError):
            circle.area("3")

        with self.assertRaises(TypeError):
            circle.perimeter("3")



