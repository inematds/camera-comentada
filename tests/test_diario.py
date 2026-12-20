import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import diario  # noqa: E402


class Escolha(unittest.TestCase):
    def test_pega_o_mais_novo_e_depois_volta(self):
        ids = ["9", "8", "7"]
        self.assertEqual(diario.escolher(ids, []), "9")
        self.assertEqual(diario.escolher(ids, ["9"]), "8")
        self.assertEqual(diario.escolher(["10"] + ids, ["9"]), "10")
        self.assertIsNone(diario.escolher(ids, ids))


if __name__ == "__main__":
    unittest.main()
