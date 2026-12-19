import unittest
from calc import add

class Math(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(add(2, 0), 2)

    def test_add(self):
        self.assertEqual(add(2, 1), 3)
