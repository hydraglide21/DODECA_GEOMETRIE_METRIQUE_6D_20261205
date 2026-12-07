import sympy as sp
from pathlib import Path

OUT = Path("IRREDUCTIBILITE_BLOC_NEGATIF_001.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

x = sp.symbols("x")

Q = (
    1324440541560378518062671887009280000000*x**3
    -160585032592717272951791347212108519600*x**2
    +2724719919615435807667887870222260784*x
    -12479177608577470784997326006407105
)

P = sp.Poly(Q, x, domain=sp.QQ)
factorisation = sp.factor_list(P.as_expr())
irreductible = P.is_irreducible

report = (
    "CONTROLE DU FACTEUR CUBIQUE\n\n"
    f"Polynome :\n{P.as_expr()}\n\n"
    f"Irreductible sur Q : {irreductible}\n\n"
    f"Factorisation sur Q :\n{factorisation}\n"
)

OUT.write_text(report)
print(report)
print("Rapport :", OUT)
