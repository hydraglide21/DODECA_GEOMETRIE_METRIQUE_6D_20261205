import sympy as sp
import mpmath as mp
from pathlib import Path

OUT = Path("BLOCS_GRAM_H6_001.txt")
assert not OUT.exists(), "Rapport déjà existant : arrêt"

R = sp.Rational

G = sp.Matrix([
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

# Ordre exact : V1,V2,V3,V6 puis V4,V5
neg = [0, 1, 2, 5]
pos = [3, 4]

Gneg = G.extract(neg, neg)
Gpos = G.extract(pos, pos)
Gcross = G.extract(neg, pos)

assert G == G.T
assert Gcross == sp.zeros(4, 2)
assert Gneg.det() != 0
assert Gpos.det() != 0

mp.mp.dps = 60

def spectrum(M):
    A = mp.matrix([
        [
            mp.mpf(int(M[i,j].p)) / int(M[i,j].q)
            for j in range(M.cols)
        ]
        for i in range(M.rows)
    ])
    values, vectors = mp.eigsy(A)
    return [mp.nstr(values[i], 50) for i in range(len(values))]

lines = [
    "DECOMPOSITION EXACTE DU GRAM RESTREINT H6",
    "",
    "ORDRE DES BASES",
    "Bloc negatif : V1,V2,V3,V6",
    "Bloc positif : V4,V5",
    "",
    "BLOC NEGATIF 4 x 4",
    str(Gneg),
    "",
    "Determinant negatif exact :",
    str(Gneg.det()),
    "",
    "Valeurs propres numeriques :"
]

lines += spectrum(Gneg)

lines += [
    "",
    "BLOC POSITIF 2 x 2",
    str(Gpos),
    "",
    "Determinant positif exact :",
    str(Gpos.det()),
    "",
    "Valeurs propres numeriques :"
]

lines += spectrum(Gpos)

lines += [
    "",
    "BLOC CROISE 4 x 2",
    str(Gcross),
    "",
    "Bloc croise exactement nul : True",
    "Les deux blocs sont non degeneres : True"
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport enregistre :", OUT)
