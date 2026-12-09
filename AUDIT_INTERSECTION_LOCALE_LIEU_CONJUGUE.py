import sympy as sp

u, v = sp.symbols("u v", real=True)
I = sp.eye(2)

Xp = sp.Matrix([[u, -v], [v, u]])
Xm = sp.Matrix([[u, v], [v, -u]])

Bp1 = sp.Matrix([[1, 0], [0, 1]])
Bp2 = sp.Matrix([[0, -1], [1, 0]])
Bm1 = sp.Matrix([[1, 0], [0, -1]])
Bm2 = sp.Matrix([[0, 1], [1, 0]])

def vec(M):
    return sp.Matrix([M[0,0], M[0,1], M[1,0], M[1,1]])

B = sp.Matrix.hstack(
    vec(Bp1), vec(Bp2), vec(Bm1), vec(Bm2)
)

print("=== LIEU IS OCLINE : DEUX BRANCHES ===")
print("X+ :")
sp.pprint(Xp)
print("X- :")
sp.pprint(Xm)

print("\nX+ transpose X+ = rho² I :",
      sp.simplify(Xp.T*Xp-(u**2+v**2)*I) == sp.zeros(2))
print("X- transpose X- = rho² I :",
      sp.simplify(Xm.T*Xm-(u**2+v**2)*I) == sp.zeros(2))

print("\n=== ESPACES TANGENTS EN P0 ===")
print("Base branche + :")
sp.pprint(sp.Matrix.hstack(vec(Bp1), vec(Bp2)))
print("Base branche - :")
sp.pprint(sp.Matrix.hstack(vec(Bm1), vec(Bm2)))
print("Rang de la base combinee :", B.rank())
print("Transversalite en P0 :", B.det() != 0)

print("\n=== CARTE LOCALE AUTOUR DE P0 PERP ===")
Yp = sp.simplify(Xp.inv())
Ym = sp.simplify(Xm.inv())
print("X+ inverse :")
sp.pprint(Yp)
print("X- inverse :")
sp.pprint(Ym)

print("Y+ appartient a la meme branche + :",
      sp.simplify(Yp[0,0]-Yp[1,1]) == 0 and
      sp.simplify(Yp[0,1]+Yp[1,0]) == 0)
print("Y- appartient a la meme branche - :",
      sp.simplify(Ym[0,0]+Ym[1,1]) == 0 and
      sp.simplify(Ym[0,1]-Ym[1,0]) == 0)

print("\n=== CONCLUSION ===")
ok = (
    sp.simplify(Xp.T*Xp-(u**2+v**2)*I) == sp.zeros(2)
    and sp.simplify(Xm.T*Xm-(u**2+v**2)*I) == sp.zeros(2)
    and B.rank() == 4
    and sp.simplify(Yp[0,0]-Yp[1,1]) == 0
    and sp.simplify(Yp[0,1]+Yp[1,0]) == 0
    and sp.simplify(Ym[0,0]+Ym[1,1]) == 0
    and sp.simplify(Ym[0,1]-Ym[1,0]) == 0
)
print("STATUT :", "TOUS LES CONTROLES PASSENT" if ok else "ECHEC")
