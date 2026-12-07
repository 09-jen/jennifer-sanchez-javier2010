import unittest
def suma(num1, num2):
    return num1 + num2
class TestSuma(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(5, 4), 9)
def resta(num1, num2):
    return num1 - num2
class TestResta(unittest.TestCase):
    def test_resta(self):
        self.assertEqual(resta(7, 5), 2)
def multiplicacion(num1, num2):
    return num1 * num2
class TestMultiplicacion(unittest.TestCase):
    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(7, 5), 35)
def division(num1, num2):
    return num1 / num2
class TestDivision(unittest.TestCase):
    def test_division(self):
        self.assertEqual(division(10, 2), 5)