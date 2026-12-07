import sympy as sp
import mpmath as mp
from pathlib import Path

SRC = Path("GRAM_RESTREINT_H6_001.py")
OUT = Path("SPECTRE_GRAM_H6_001.txt")

assert SRC.is_file(), "Script source absent"
assert not OUT.exists(), "Rapport déjà existant : arrêt"

# Reprise du calcul exact déjà validé.
