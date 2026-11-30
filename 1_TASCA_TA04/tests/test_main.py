"""
Bateria de proves unitàries (tests/test_main.py)
Grup G6 · Institut Tecnològic de Barcelona
Comprova que la neteja, el càlcul i les conversions funcionen correctament.
Execució: python -m unittest tests/test_main.py
"""
import unittest
from pathlib import Path
from src.eines import valida_incidencia
from src.calculs import neteja_dades

class TestTA04(unittest.TestCase):
    
    def test_valida_incidencia_correcta(self):
        inc_ok = {
            "id": "INC-00001",
            "data_inici": "11/5/2026 10:00:00",
            "descripcio": "El projector no projecta imatge",
            "email": "alumne@itb.cat"
        }
        ok, motiu = valida_incidencia(inc_ok, set())
        self.assertTrue(ok)
        self.assertEqual(motiu, "Vàlida")
        
    def test_filtra_anomalia_any_2064(self):
        inc_erronia = {
            "id": "INC-00002",
            "data_inici": "11/5/2064 10:00:00",
            "descripcio": "Avaria del futur",
            "email": "test@itb.cat"
        }
        ok, motiu = valida_incidencia(inc_erronia, set())
        self.assertFalse(ok)
        self.assertIn("2064", motiu)
        
    def test_filtra_descripcio_buida(self):
        inc_buida = {
            "id": "INC-00003",
            "data_inici": "11/5/2026 10:00:00",
            "descripcio": "   ",
            "email": "test@itb.cat"
        }
        ok, motiu = valida_incidencia(inc_buida, set())
        self.assertFalse(ok)
        self.assertIn("buida", motiu)
        
    def test_filtra_id_duplicat(self):
        inc = {
            "id": "INC-00001",
            "data_inici": "11/5/2026 10:00:00",
            "descripcio": "Problema de xarxa",
            "email": "test@itb.cat"
        }
        vistos = {"INC-00001"}
        ok, motiu = valida_incidencia(inc, vistos)
        self.assertFalse(ok)
        self.assertIn("duplicat", motiu)

if __name__ == '__main__':
    unittest.main()