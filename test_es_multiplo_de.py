import unittest
from math_utils import es_multiplo_de 

class TestEsMultiplo(unittest.TestCase):
    def test_4_es_multiplo_de_8(self):
        self.assertFalse(es_multiplo_de(4,8))
    def test_2_es_multiplo_de_0(self):
        self.assertFalse(es_multiplo_de(2,0))
    def test_10_es_multiplo_de_5(self):
        self.assertTrue(es_multiplo_de(10,5))

if __name__ == "__main__":
    unittest.main()