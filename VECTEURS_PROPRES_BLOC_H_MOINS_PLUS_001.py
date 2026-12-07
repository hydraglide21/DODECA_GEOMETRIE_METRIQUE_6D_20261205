import sympy as sp
import mpmath as mp
from pathlib import Path

OUT = Path("VECTEURS_PROPRES_BLOC_H_MOINS_PLUS_001.txt")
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

lines = [
    "VECTEURS PROPRES DU BLOC H-+",
    "Base : W1=V1+V3, W2=V2, W3=V6",
    "Precision : 80 chiffres",
    "Normalisation : maximum des coordonnees absolues = 1",
    ""
]

for k in range(3):
    lam = values[k]
    v = [vectors[i,k] for i in range(3)]

    scale = max(abs(q) for q in v)
    v = [q/scale for q in v]

    residual = [
        sum(G[i,j]*v[j] for j in range(3)) - lam*v[i]
        for i in range(3)
    ]

    residual_max = max(abs(q) for q in residual)

    lines += [
        f"MODE {k+1}",
        "Valeur propre : " + mp.nstr(lam, 75),
        "Coordonnee W1 : " + mp.nstr(v[0], 75),
        "Coordonnee W2 : " + mp.nstr(v[1], 75),
        "Coordonnee W3 : " + mp.nstr(v[2], 75),
        "Residuel maximal : " + mp.nstr(residual_max, 10),
        ""
    ]

lines += [
    "Valeurs propres croissantes : "
    + str(all(values[i] < values[i+1] for i in range(2))),
    "FIN"
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
