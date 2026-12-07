import sympy as sp
import mpmath as mp
from pathlib import Path

OUT = Path("ANGLES_GRAM_BLOC_H_MOINS_PLUS_001.txt")
assert not OUT.exists(), "Rapport deja existant : arret"

mp.mp.dps = 80

a = sp.Rational(8900719, 423263232)
b = sp.Rational(-1226737900313, 165422293545600)
c = sp.Rational(-107034833442613, 27617645770041600)
d = sp.Rational(24675685478305732019, 323256700949241150000)
e = sp.Rational(2223745561739483478199, 53968475882287593900000)
f = sp.Rational(309935273126027562400979, 9010165544919062105400000)

G_exact = sp.Matrix([
    [a, b, c],
    [b, d, e],
    [c, e, f]
])

G = mp.matrix(3, 3)
for i in range(3):
    for j in range(3):
        G[i,j] = mp.mpf(str(G_exact[i,j]))

values, vectors = mp.eigsy(G)
U = []

for k in range(3):
    v = [vectors[i,k] for i in range(3)]
    scale = max(abs(q) for q in v)
    U.append([q/scale for q in v])

def gram_product(u, v):
    return sum(
        u[i] * G[i,j] * v[j]
        for i in range(3) for j in range(3)
    )

lines = [
    "ANGLES DES MODES DANS LA METRIQUE DE GRAM",
    "Base : W1=V1+V3, W2=V2, W3=V6",
    "Precision : 80 chiffres",
    ""
]

for i in range(3):
    norm2 = gram_product(U[i], U[i])
    lines.append(
        f"Norme au carre du mode {i+1} : "
        + mp.nstr(norm2, 60)
    )

lines.append("")

for i, j in [(0,1), (0,2), (1,2)]:
    prod = gram_product(U[i], U[j])
    ni = gram_product(U[i], U[i])
    nj = gram_product(U[j], U[j])
    cosine = prod / mp.sqrt(ni*nj)
    angle = mp.degrees(mp.acos(max(-1, min(1, cosine))))

    lines += [
        f"PAIRE {i+1}-{j+1}",
        "Produit scalaire de Gram : " + mp.nstr(prod, 30),
        "Cosinus : " + mp.nstr(cosine, 30),
        "Angle en degres : " + mp.nstr(angle, 40),
        ""
    ]

lines += [
    "Orthogonalite numerique des trois modes : "
    + str(all(
        abs(gram_product(U[i], U[j])) < mp.mpf("1e-70")
        for i,j in [(0,1),(0,2),(1,2)]
    )),
    "",
    "FIN"
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
