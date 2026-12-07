import sympy as sp
from pathlib import Path

OUT = Path("BLOC_POSITIF_EXACT_002.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

l = sp.symbols("lambda")
G = sp.Matrix([
    [sp.Rational(1,210), sp.Rational(2,315)],
    [sp.Rational(2,315), sp.Rational(8,315)]
])

P = sp.factor(G.charpoly(l).as_expr())
roots = [
    (sp.Integer(19)-sp.sqrt(105))/1260,
    (sp.Integer(19)+sp.sqrt(105))/1260
]

lines = [
    "ANALYSE EXACTE DU BLOC POSITIF",
    "",
    "Polynome caracteristique :",
    str(P),
    ""
]

for i, lam in enumerate(roots, 1):
    v = sp.Matrix([
        1,
        sp.simplify(sp.Rational(315,2)*(lam-sp.Rational(1,210)))
    ])
    residual = G*v-lam*v
    assert residual == sp.zeros(2,1)

    lines += [
        f"VALEUR PROPRE {i} : {sp.radsimp(lam)}",
        "VECTEUR PROPRE :",
        str(v),
        "RESIDU EXACT :",
        str(residual),
        ""
    ]

report = "\n".join(lines)
OUT.write_text(report)
print(report)
print("VERIFICATION EXACTE : PASS")
print("Rapport :", OUT)
