import sympy as sp
from pathlib import Path

OUT = Path("BLOC_NEGATIF_EXACT_001.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

l = sp.symbols("lambda")

G = sp.Matrix([
    [sp.Rational(8900719,846526464),
     sp.Rational(-1226737900313,330844587091200),
     0,
     sp.Rational(-107034833442613,55235291540083200)],

    [sp.Rational(-1226737900313,330844587091200),
     sp.Rational(24675685478305732019,323256700949241150000),
     sp.Rational(-1226737900313,330844587091200),
     sp.Rational(2223745561739483478199,53968475882287593900000)],

    [0,
     sp.Rational(-1226737900313,330844587091200),
     sp.Rational(8900719,846526464),
     sp.Rational(-107034833442613,55235291540083200)],

    [sp.Rational(-107034833442613,55235291540083200),
     sp.Rational(2223745561739483478199,53968475882287593900000),
     sp.Rational(-107034833442613,55235291540083200),
     sp.Rational(309935273126027562400979,9010165544919062105400000)]
])

assert G == G.T

P = sp.factor(G.charpoly(l).as_expr())
detG = sp.factor(G.det())

lines = [
    "POLYNOME CARACTERISTIQUE EXACT - BLOC NEGATIF",
    "",
    "Dimension : 4",
    "Matrice symetrique : True",
    "",
    "Polynome caracteristique factorise :",
    str(P),
    "",
    "Determinant exact :",
    str(detG),
    "",
    "Valeurs propres numeriques de controle :"
]

for val in sp.nroots(P, n=30, maxsteps=200):
    lines.append(str(val))

report = "\n".join(lines)
OUT.write_text(report)

print(report)
print("\nRAPPORT ENREGISTRE :", OUT)
