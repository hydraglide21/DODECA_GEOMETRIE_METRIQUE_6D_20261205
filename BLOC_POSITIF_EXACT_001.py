import sympy as sp
from pathlib import Path

OUT = Path("BLOC_POSITIF_EXACT_001.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

l = sp.symbols("lambda")
G = sp.Matrix([
    [sp.Rational(1,210), sp.Rational(2,315)],
    [sp.Rational(2,315), sp.Rational(8,315)]
])

P = sp.factor(G.charpoly(l).as_expr())
roots = sp.solve(P, l)

lines = [
    "ANALYSE EXACTE DU BLOC POSITIF",
    "",
    "Matrice :",
    str(G),
    "",
    "Polynome caracteristique :",
    str(P),
    "",
    "Valeurs propres exactes :"
]

for i, lam in enumerate(sorted(roots, key=lambda x: float(x))):
    v = sp.Matrix([
        1,
        sp.simplify(sp.Rational(315,2)*(lam-sp.Rational(1,210)))
    ])
    assert G*v == lam*v
    lines += [
        "",
        f"Valeur propre {i+1} : {sp.radsimp(lam)}",
        "Vecteur propre exact :",
        str(v)
    ]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
