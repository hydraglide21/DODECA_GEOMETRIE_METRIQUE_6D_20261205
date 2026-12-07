import sympy as sp
import mpmath as mp
from pathlib import Path

OUT = Path("SPECTRE_GRAM_H6_002.txt")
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

assert G == G.T
assert G.det() == R(
"22214730649008011437594122906884368241699/"
"2781212175425139473273314553099203725626572800000000"
)

mp.mp.dps = 60

def to_mp(q):
    return mp.mpf(int(q.p)) / int(q.q)

A = mp.matrix([
    [to_mp(G[i,j]) for j in range(6)]
    for i in range(6)
])

vals, vecs = mp.eigsy(A)

lines = [
    "SPECTRE DU GRAM RESTREINT H6",
    "Matrice exacte : 6 x 6",
    "Diagonalisation numerique : 60 chiffres",
    ""
]

for i in range(6):
    lines.append(
        f"VALEUR PROPRE {i+1} : {mp.nstr(vals[i], 55)}"
    )

lines += [
    "",
    "Toutes les valeurs propres positives : "
    + str(all(vals[i] > 0 for i in range(6))),
    "Rapport maximum/minimum : "
    + mp.nstr(vals[5]/vals[0], 40)
]

report = "\n".join(lines) + "\n"
OUT.write_text(report)
print(report)
print("Rapport cree :", OUT)
