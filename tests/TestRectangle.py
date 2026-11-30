import unittest
import rectangle


class TestRectangle(unittest.TestCase): 
    def test_area_float(self):
        self.assertAlmostEqual(rectangle.area(4.6, 2.3), 4.6 * 2.3)

    def test_perimeter_float(self):
        self.assertAlmostEqual(rectangle.perimeter(4.6, 2.3), (4.6 + 2.3) * 2)
