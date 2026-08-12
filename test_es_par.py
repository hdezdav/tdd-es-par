import unittest
from math_utils import es_par 

class TestEsPar(unittest.TestCase):
    def test_4_es_par(self):
        self.assertTrue(es_par(4))
    def test_8_es_par(self):
        self.assertTrue(es_par(8))
    def test_11_es_par(self):
        self.assertTrue(es_par(11))
    def test_32425_es_par(self):
        self.assertTruep(es_par(32425))

if __name__ == "__main__":
    unittest.main()