import unittest
from calculator import calculate

class CalculatorTests(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(calculate('7*45'), '315')
    def test_percentage(self):
        self.assertEqual(calculate('15/100*800'), '120')
    def test_algebra(self):
        self.assertEqual(calculate('2*x+3=11'), 'Solutions for x: [4]')
    def test_invalid(self):
        self.assertTrue(calculate('__import__("os")').startswith('Calculation error'))
        self.assertTrue(calculate('1/0').startswith('Calculation error'))
    def test_assignment_arithmetic(self):
        self.assertEqual(calculate('12*25'), '300')
    def test_assignment_percentage(self):
        self.assertEqual(calculate('15/100*2400'), '360')
    def test_assignment_algebra(self):
        self.assertEqual(calculate('3*x+5=20'), 'Solutions for x: [5]')

if __name__ == '__main__':
    unittest.main()
