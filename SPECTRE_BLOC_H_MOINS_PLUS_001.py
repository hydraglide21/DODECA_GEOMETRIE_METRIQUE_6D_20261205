import sympy as sp
from pathlib import Path

OUT = Path("SPECTRE_BLOC_H_MOINS_PLUS_001.txt")
assert not OUT.exists(), "Rapport deja existant : arret"

a = sp.Rational(8900719, 423263232)
b = sp.Rational(-1226737900313, 165422293545600)
c = sp.Rational(-107034833442613, 27617645770041600)
d = sp.Rational(24675685478305732019, 323256700949241150000)
e = sp.Rational(2223745561739483478199, 53968475882287593900000)
f = sp.Rational(309935273126027562400979, 9010165544919062105400000)

G = sp.Matrix([
    [a, b, c],
    [b, d, e],
    [c, e, f]
])

lam = sp.symbols("lambda")

assert G == G.T

poly = G.charpoly(lam).as_expr()
poly = sp.factor(poly)
factorisation = sp.factor_list(poly, lam)

mineurs = [
    sp.factor(G[:1,:1].det()),
    sp.factor(G[:2,:2].det()),
    sp.factor(G.det())
]

racines = sp.nroots(poly, n=50, maxsteps=300)

lines = [
    "SPECTRE EXACT DU BLOC H-+",
    "",
    "MATRICE GRAM :",
    str(G),
    "",
    "POLYNOME CARACTERISTIQUE DET(lambda I - G) :",
    str(poly),
    "",
    "FACTORISATION SUR Q :",
    str(factorisation),
    "",
    "IRREDUCTIBILITE DU POLYNOME :",
    str(sp.Poly(poly, lam).is_irreducible),
    "",
    "MINEURS PRINCIPAUX :",
    str(mineurs),
    "",
    "POSITIVITE PAR CRITERE DE SYLVESTER :",
    str(all(v > 0 for v in mineurs)),
    "",
    "TROIS RACINES NUMERIQUES :"
]

for i, root in enumerate(racines, 1):
    lines.append(f"lambda_{i} = {root}")

lines += [
    "",
    "SOMME DES RACINES = TRACE : "
    + str(sp.factor(sum(racines) - sp.trace(G))),
    "PRODUIT DES RACINES = DETERMINANT : "
    + str(sp.factor(G.det())),
    "",
    "FIN"
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
