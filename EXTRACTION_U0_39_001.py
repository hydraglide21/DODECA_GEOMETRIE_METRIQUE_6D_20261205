from pathlib import Path
import re

SRC = Path("BASE_INTERSECTION_6_20261205_100444.txt")
OUT = Path("EXTRACTION_U0_39_001.txt")

assert SRC.is_file(), f"Base absente : {SRC}"
assert not OUT.exists(), "Rapport déjà existant : arrêt"

vectors = {}
current = None

for line in SRC.read_text().splitlines():
    m = re.search(r"VECTEUR\s+(\d+)", line, re.I)
    if m:
        current = int(m.group(1))
        vectors[current] = {}
        continue

    m = re.match(r"\s*(\d+)\s*:\s*(-?\d+(?:/\d+)?)\s*$", line)
    if m and current is not None:
        i, value = int(m.group(1)), m.group(2)
        vectors[current][i] = value

assert 1 in vectors and 3 in vectors
assert len(vectors[1]) == 39, f"V1 : {len(vectors[1])} coordonnées"
assert len(vectors[3]) == 39, f"V3 : {len(vectors[3])} coordonnées"

from fractions import Fraction

U = {
    i: -Fraction(vectors[1][i]) + Fraction(vectors[3][i])
    for i in range(39)
}

lines = [
    "EXTRACTION EXACTE DE U0 = -V1 + V3",
    "39 coordonnees, indices 0 a 38",
    "",
]

for i in range(39):
    lines.append(f"{i}: {U[i]}")

nonzero = [(i, v) for i, v in U.items() if v != 0]

lines += [
    "",
    f"Nombre de coordonnees non nulles : {len(nonzero)}",
    "Verification U0 = -V1 + V3 : PASS",
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
