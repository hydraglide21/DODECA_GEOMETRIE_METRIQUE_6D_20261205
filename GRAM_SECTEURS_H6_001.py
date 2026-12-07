import json
import re
import sympy as sp
from pathlib import Path

SRC = Path("TENSEURS_39_V1.json")
BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
OUT = Path("GRAM_SECTEURS_H6_001.txt")

assert SRC.is_file() and BASE.is_file()
assert not OUT.exists(), "Rapport deja existant : arret"

x, y, z = sp.symbols("x y z")
loc = {"x": x, "y": y, "z": z}

data = json.loads(SRC.read_text())
T = [
    sp.Matrix([
        [sp.sympify(data["tensors"][k][i][j], locals=loc)
         for j in range(3)]
        for i in range(3)
    ])
    for k in range(39)
]

vectors = {}
current = None
for line in BASE.read_text().splitlines():
    m = re.search(r"VECTEUR\s+(\d+)", line, re.I)
    if m:
        current = int(m.group(1))
        vectors[current] = {}
        continue
    m = re.match(r"\s*(\d+)\s*:\s*(-?\d+(?:/\d+)?)\s*$", line)
    if m and current is not None:
        vectors[current][int(m.group(1))] = sp.Rational(m.group(2))

assert len(vectors) == 6
assert all(len(vectors[k]) == 39 for k in range(1, 7))

B = sp.Matrix(39, 6, lambda i,j: vectors[j+1][i])
assert B.rank() == 6

def combine(c):
    A = sp.zeros(3)
    for i in range(39):
        A += c[i] * T[i]
    return A

def integral(poly):
    total = sp.Rational(0)
    for powers, coeff in sp.Poly(
        sp.expand(poly), x, y, z
    ).terms():
        factor = sp.Rational(1)
        for n in powers:
            if n % 2:
                factor = 0
                break
            factor *= sp.Rational(1, 2**n * (n+1))
        total += coeff * factor
    return total

def inner(A, D):
    total = 0
    for i in range(3):
        for j in range(3):
            total += integral(A[i,j] * D[i,j])
    return sp.factor(total)

V = [combine(B[:,j]) for j in range(6)]

G = sp.Matrix(6, 6, lambda i,j: inner(V[i], V[j]))
assert G == G.T
assert G.det() != 0

# Colonnes : V4, V5, V1+V3, V2, V6, V1-V3
C = sp.zeros(6, 6)
C[3,0] = 1
C[4,1] = 1
C[0,2] = 1
C[2,2] = 1
C[1,3] = 1
C[5,4] = 1
C[0,5] = 1
C[2,5] = -1

K = C.T * G * C
assert K == K.T

blocks = {
    "H++ (V4,V5)": (0, 2),
    "H-+ (V1+V3,V2,V6)": (2, 5),
    "H-- (V1-V3)": (5, 6)
}

lines = [
    "GRAM EXACT DES SECTEURS DE H6",
    "Integration exacte sur [-1/2,1/2]^3",
    "",
    "GRAM DANS LA BASE ORIGINALE V1,...,V6 :",
    str(G),
    "",
    "GRAM DANS LA BASE DES TROIS SECTEURS :",
    str(K),
    ""
]

for name, (a,b) in blocks.items():
    block = K[a:b, a:b]
    lines += [
        name,
        "Dimension : " + str(b-a),
        "Matrice Gram :",
        str(block),
        "Determinant : " + str(sp.factor(block.det())),
        ""
    ]

cross = K[:2,2:5].row_join(K[:2,5:6])
cross2 = K[2:5,5:6]
orthogonal = all(v == 0 for v in cross) and all(v == 0 for v in cross2)

lines += [
    "Bloc croise H++ / H-+ / H-- nul : " + str(orthogonal),
    "Determinant Gram total : " + str(sp.factor(K.det())),
    "Verification determinant changement de base : "
    + str(sp.factor(K.det() - G.det() * C.det()**2) == 0),
    "",
    "FIN"
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
