import unittest
from datetime import time

from horarios import Clase, hay_traslape


class PruebasDeHorario(unittest.TestCase):
    def setUp(self):
        self.primera = Clase("B-12", time(9), time(10))

    def test_clases_que_coinciden(self):
        segunda = Clase("B-12", time(9, 30), time(10, 30))
        self.assertTrue(hay_traslape(self.primera, segunda))

    def test_clases_consecutivas(self):
        siguiente = Clase("B-12", time(10), time(11))
        self.assertFalse(hay_traslape(self.primera, siguiente))

    def test_clases_en_aulas_distintas(self):
        simultanea = Clase("C-04", time(9), time(10))
        self.assertFalse(hay_traslape(self.primera, simultanea))

    def test_rechaza_intervalo_invalido(self):
        with self.assertRaises(ValueError):
            Clase("B-12", time(11), time(10))
