import sympy as sp
import re
from itertools import combinations

x, y, z = sp.symbols("x y z")
H = sp.zeros(6, 6)

with open("METRIQUE_H6_001.txt") as f:
    for line in f:
        m = re.match(r"H\[(\d+),(\d+)\]\s*=\s*(.*)", line.strip())
        if m:
            i, j = int(m.group(1))-1, int(m.group(2))-1
            H[i,j] = sp.sympify(
                m.group(3), locals={"x":x, "y":y, "z":z}
            )

M = H.subs(x, -sp.Rational(1, 2))
indices = list(combinations(range(6), 5))

print("PREUVE SYMBOLIQUE SUR x=-1/2")
print("Calcul des 36 mineurs d'ordre 5...")

non_nuls = 0

for rows in indices:
    for cols in indices:
        d = sp.factor(M.extract(rows, cols).det(method="domain-ge"))
        if d != 0:
            non_nuls += 1
            print("MINEUR NON NUL :", rows, cols)
            print("DETERMINANT :", d)
            break
    if non_nuls:
        break

if non_nuls == 0:
    print("LES 36 MINEURS SONT IDENTIQUEMENT NULS")
    print("RANG H <= 4 SUR TOUT LE PLAN x=-1/2")

print("FIN DU TEST")
