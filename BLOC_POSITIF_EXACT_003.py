import sympy as sp
from pathlib import Path

OUT = Path("BLOC_POSITIF_EXACT_003.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

l = sp.symbols("lambda")

G = sp.Matrix([
    [sp.Rational(1,210), sp.Rational(2,315)],
    [sp.Rational(2,315), sp.Rational(8,315)]
])

P = sp.factor(G.charpoly(l).as_expr())

roots = [
    (19-sp.sqrt(233))/1260,
    (19+sp.sqrt(233))/1260
]

lines = [
    "BLOC POSITIF : VERIFICATION EXACTE",
    "",
    "Polynome caracteristique :",
    str(P),
    ""
]

for i, lam in enumerate(roots, 1):
    b = sp.simplify(sp.Rational(315,2)*(lam-sp.Rational(1,210)))
    v = sp.Matrix([1,b])

    residual = G*v-lam*v
    residual = residual.applyfunc(sp.simplify)

    assert all(x == 0 for x in residual)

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
