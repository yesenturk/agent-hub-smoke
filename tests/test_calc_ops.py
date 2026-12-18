from inspect import signature

from unittest import TestCase

from smoke import calc


class TestCalcOps(TestCase):
    def test_mul(self):
        assert calc.mul(3, 4) == 12


    def test_div(self):
        assert calc.div(8, 2) == 4.0


    def test_div_by_zero(self):
        with self.assertRaises(ValueError):
            calc.div(1, 0)


    def test_add(self):
        assert calc.add(2, 3) == 5


    def test_add_signature(self):
        assert str(signature(calc.add)) == "(a: int, b: int) -> int"
