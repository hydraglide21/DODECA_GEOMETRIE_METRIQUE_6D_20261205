import sympy as sp
from pathlib import Path

OUT = Path("VECTEUR_RATIONNEL_NEGATIF_001.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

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

lam = sp.Rational(8900719,846526464)
A = G - lam*sp.eye(4)

assert A.det() == 0

basis = A.nullspace()
assert len(basis) == 1

v = basis[0]
den = sp.ilcm(*[x.q for x in v])
v = sp.simplify(den*v)

pgcd = sp.igcd(*[int(x) for x in v if x != 0])
v = v.applyfunc(lambda x: x/pgcd)

assert G*v == lam*v

report = (
    "VECTEUR PROPRE RATIONNEL EXACT\n\n"
    f"Valeur propre : {lam}\n\n"
    f"Vecteur dans la base (V1,V2,V3,V6) :\n{v}\n\n"
    f"Verification Gv-lambda*v :\n{G*v-lam*v}\n"
)

OUT.write_text(report)
print(report)
print("VERIFICATION EXACTE : PASS")
print("Rapport :", OUT)
