import re
import json
import sympy as sp
from pathlib import Path

SRC = Path("TENSEURS_39_V1.json")
BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
OUT = Path("GRAM_RESTREINT_H6_001.txt")

assert SRC.is_file(), "TENSEURS_39_V1.json absent"
assert BASE.is_file(), "Base exacte H6 absente"
assert not OUT.exists(), "Rapport déjà existant : arrêt"

# --------------------------------------------------
# 1. Lecture des 39 tenseurs
# --------------------------------------------------

data = json.loads(SRC.read_text())
assert data["schema"] == "DODECA_TENSEURS_39_V1"
assert len(data["tensors"]) == 39

x, y, z = sp.symbols("x y z")
variables = (x, y, z)

tensors = []
for matrix in data["tensors"]:
    tensors.append([
        [
            sp.Poly(sp.sympify(matrix[i][j]), *variables)
            for j in range(3)
        ]
        for i in range(3)
    ])

# --------------------------------------------------
# 2. Intégration exacte sur [-1/2,1/2]^3
# --------------------------------------------------

def integral(poly):
    total = sp.Rational(0)

    for powers, coeff in poly.terms():
        factor = sp.Rational(1)

        for n in powers:
            if n % 2:
                factor = 0
                break
            factor *= sp.Rational(1, 2**n * (n + 1))

        total += coeff * factor

    return total

# --------------------------------------------------
# 3. Reconstruction exacte du Gram 39 x 39
# --------------------------------------------------

print("Construction du Gram exact 39 x 39...")
G = sp.zeros(39)

for a in range(39):
    for b in range(a, 39):
        value = sp.Rational(0)

        for i in range(3):
            for j in range(3):
                value += integral(
                    tensors[a][i][j] * tensors[b][i][j]
                )

        G[a, b] = value
        G[b, a] = value

assert G == G.T
rang_G = G.rank()
assert rang_G == 39

print("Rang exact du Gram :", rang_G)

# --------------------------------------------------
# 4. Lecture de la base exacte H6
# --------------------------------------------------

txt = BASE.read_text()
Bcols = {}
courant = None

for ligne in txt.splitlines():
    m = re.search(r"VECTEUR\s+(\d+)", ligne)

    if m:
        courant = int(m.group(1))
        assert courant not in Bcols, "Vecteur répété"
        Bcols[courant] = [sp.Rational(0)] * 39
        continue

    if courant is not None:
        m = re.match(
            r"\s*(\d+)\s*:\s*([+-]?\d+(?:/\d+)?)\s*$",
            ligne
        )

        if m:
            i = int(m.group(1))
            assert 0 <= i < 39
            Bcols[courant][i] = sp.Rational(m.group(2))

assert sorted(Bcols) == [1, 2, 3, 4, 5, 6], (
    f"Vecteurs détectés : {sorted(Bcols)}"
)

B = sp.Matrix.hstack(*[
    sp.Matrix(Bcols[k]) for k in range(1, 7)
])

assert B.shape == (39, 6)
assert B.rank() == 6

print("Base H6 lue : 6 vecteurs")
print("Rang exact de B :", B.rank())

# --------------------------------------------------
# 5. Calcul exact B^T G B
# --------------------------------------------------

print("Calcul de B.T * G * B...")
GH6 = B.T * G * B

assert GH6.shape == (6, 6)
assert GH6 == GH6.T
assert GH6.det() != 0

print("Matrice symétrique :", GH6 == GH6.T)
print("Déterminant non nul :", GH6.det() != 0)
print("Déterminant exact :", GH6.det())

# --------------------------------------------------
# 6. Rapport
# --------------------------------------------------

lines = [
    "GRAM RESTREINT A H6",
    "Calcul exact en fractions rationnelles",
    "",
    "Source tenseurs : " + str(SRC),
    "Source base : " + str(BASE),
    "",
    "Rang de G : " + str(rang_G),
    "Rang de B : " + str(B.rank()),
    "Dimension H6 : 6",
    "Symetrie de B.T*G*B : True",
    "",
    "MATRICE G_H6 = B.T * G * B",
    ""
]

for i in range(6):
    lines.append(
        "Ligne " + str(i + 1) + " : " +
        " | ".join(str(GH6[i, j]) for j in range(6))
    )

lines += [
    "",
    "DETERMINANT EXACT",
    str(GH6.det()),
    "",
    "POLYNOME CARACTERISTIQUE",
    str(GH6.charpoly().as_expr()),
    ""
]

OUT.write_text("\n".join(lines))

print("\nMATRICE G_H6 :")
sp.pprint(GH6)

print("\nDETERMINANT EXACT :")
print(GH6.det())

print("\nRapport enregistré :", OUT)
