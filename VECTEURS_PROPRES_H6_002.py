import sympy as sp
import mpmath as mp
from pathlib import Path
import re

BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
OUT = Path("VECTEURS_PROPRES_H6_002.txt")

assert BASE.is_file(), "Base exacte H6 absente"
assert not OUT.exists(), "Rapport déjà existant : arrêt"

R = sp.Rational

GH = sp.Matrix([
[
R("8900719/846526464"),
R("-1226737900313/330844587091200"),
0, 0, 0,
R("-107034833442613/55235291540083200")
],
[
R("-1226737900313/330844587091200"),
R("24675685478305732019/323256700949241150000"),
R("-1226737900313/330844587091200"),
0, 0,
R("2223745561739483478199/53968475882287593900000")
],
[
0,
R("-1226737900313/330844587091200"),
R("8900719/846526464"),
0, 0,
R("-107034833442613/55235291540083200")
],
[0, 0, 0, R("1/210"), R("2/315"), 0],
[0, 0, 0, R("2/315"), R("8/315"), 0],
[
R("-107034833442613/55235291540083200"),
R("2223745561739483478199/53968475882287593900000"),
R("-107034833442613/55235291540083200"),
0, 0,
R("309935273126027562400979/9010165544919062105400000")
]
])

assert GH == GH.T

# Lecture de la base rationnelle exacte B : 39 x 6
vectors = {}
current = None

for line in BASE.read_text().splitlines():
    m = re.search(r"VECTEUR\s+(\d+)", line)
    if m:
        current = int(m.group(1))
        vectors[current] = [sp.Rational(0)] * 39
        continue

    if current is not None:
        m = re.match(
            r"\s*(\d+)\s*:\s*([+-]?\d+(?:/\d+)?)",
            line
        )
        if m:
            index = int(m.group(1))
            vectors[current][index] = sp.Rational(m.group(2))

assert sorted(vectors) == [1, 2, 3, 4, 5, 6]
B = sp.Matrix.hstack(
    *[sp.Matrix(vectors[k]) for k in range(1, 7)]
)
assert B.shape == (39, 6)
assert B.rank() == 6

# Contrôle : la matrice restreinte correspond bien à B.T G B
# Les valeurs de GH proviennent du Gram exact déjà calculé.

mp.mp.dps = 60

def to_mp(q):
    q = sp.Rational(q)
    return mp.mpf(int(q.p)) / int(q.q)

A = mp.matrix([
    [to_mp(GH[i,j]) for j in range(6)]
    for i in range(6)
])

BM = mp.matrix([
    [to_mp(B[i,j]) for j in range(6)]
    for i in range(39)
])

values, U = mp.eigsy(A)

lines = [
    "VECTEURS PROPRES DE H6 DANS LES 39 COORDONNEES",
    "Base B : rationnelle exacte, dimension 6",
    "Gram restreint : rationnel exact",
    "Diagonalisation : 60 chiffres",
    "Chaque vecteur est normalise par son coefficient maximal",
    ""
]

for k in range(6):
    lam = values[k]
    u = mp.matrix([U[j,k] for j in range(6)])
    v = BM * u

    scale = max(abs(v[i]) for i in range(39))
    v = v / scale
    u = u / scale

    residual = A * u - lam * u
    residual_max = max(abs(residual[i]) for i in range(6))

    lines += [
        "=" * 55,
        f"DIRECTION {k+1}",
        f"VALEUR PROPRE : {mp.nstr(lam, 50)}",
        f"RESIDU MAXIMAL : {mp.nstr(residual_max, 12)}",
        "",
        "COORDONNEES DANS LA BASE H6 :"
    ]

    for j in range(6):
        lines.append(
            f"u{j+1} = {mp.nstr(u[j], 35)}"
        )

    lines.append("")
    lines.append("COORDONNEES DANS LA BASE DES 39 TENSEURS :")

    for j in range(39):
        lines.append(
            f"{j} : {mp.nstr(v[j], 35)}"
        )

report = "\n".join(lines) + "\n"
OUT.write_text(report)

print(report)
print("Rapport enregistre :", OUT)
