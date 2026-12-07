from pathlib import Path
import re
import mpmath as mp

mp.mp.dps = 60

BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
MODES = Path("VECTEURS_PROPRES_H6_018.txt")
RAPPORT = Path("COMPARAISON_H6_MODES_005.txt")

assert BASE.is_file()
assert MODES.is_file()
assert not RAPPORT.exists()

def lire_base():
    txt = BASE.read_text()
    V = {}
    courant = None

    for ligne in txt.splitlines():
        m = re.search(r"VECTEUR\s+(\d+)", ligne)
        if m:
            courant = int(m.group(1))
            V[courant] = [mp.mpf(0)] * 39
            continue

        if courant is not None:
            m = re.search(r"(\d+)\s*:\s*([+-]?\d+(?:/\d+)?)", ligne)
            if m:
                i = int(m.group(1))
                a = m.group(2)
                if "/" in a:
                    p, q = a.split("/")
                    V[courant][i] = mp.mpf(p) / mp.mpf(q)
                else:
                    V[courant][i] = mp.mpf(a)

    assert sorted(V) == [1, 2, 3, 4, 5, 6]
    return V

def lire_modes():
    txt = MODES.read_text()
    resultats = {"NEGATIF": [], "POSITIF": []}

    # Séparation des deux secteurs.
    mneg = re.search(r"SECTEUR\s+NEGATIF", txt, re.I)
    mpos = re.search(r"SECTEUR\s+POSITIF", txt, re.I)
    assert mneg and mpos

    blocs = {
        "NEGATIF": txt[mneg.end():mpos.start()],
        "POSITIF": txt[mpos.end():]
    }

    for secteur, bloc in blocs.items():
        # Chaque valeur propre commence un nouveau vecteur.
        debuts = list(re.finditer(r"Valeur propre\s*:", bloc, re.I))
        print(secteur, "- valeurs propres trouvées :", len(debuts))

        for k, debut in enumerate(debuts):
            fin = debuts[k+1].start() if k+1 < len(debuts) else len(bloc)
            morceau = bloc[debut.end():fin]
            v = [mp.mpf(0)] * 39

            for c in re.finditer(
                r"c\[(\d+)\]\s*=\s*"
                r"([+-]?(?:\d+(?:\.\d*)?|\.\d+)"
                r"(?:[eE][+-]?\d+)?)",
                morceau
            ):
                v[int(c.group(1))] = mp.mpf(c.group(2))

            assert any(x != 0 for x in v), (
                f"Bloc sans coefficients : {secteur}, direction {k+1}"
            )
            resultats[secteur].append(v)

    print("Directions négatives :", len(resultats["NEGATIF"]))
    print("Directions positives :", len(resultats["POSITIF"]))

    assert len(resultats["NEGATIF"]) == 3
    assert len(resultats["POSITIF"]) == 3
    return resultats

def orthonormaliser(vecteurs):
    A = mp.matrix(39, len(vecteurs))
    for j, v in enumerate(vecteurs):
        for i in range(39):
            A[i,j] = v[i]

    Q, R = mp.qr(A)
    n = len(vecteurs)
    return mp.matrix([[Q[i,j] for j in range(n)] for i in range(39)])

def comparer(H, E):
    QH = orthonormaliser(H)
    QE = orthonormaliser(E)
    C = QH.T * QE
    valeurs = mp.eigsy(C.T * C, eigvals_only=True)
    n = min(len(H), len(E))
    valeurs = list(valeurs)[-n:]
    cs = [
        mp.sqrt(max(mp.mpf(0), min(mp.mpf(1), x)))
        for x in valeurs
    ]
    return sorted(cs, reverse=True)

base = lire_base()
modes = lire_modes()

secteurs = [
    ("NEGATIF", [base[i] for i in (1, 2, 3, 6)], modes["NEGATIF"]),
    ("POSITIF", [base[i] for i in (4, 5)], modes["POSITIF"])
]

lignes = ["COMPARAISON H6 / MODES PROPRES", "Précision : 60 chiffres", ""]

for nom, H, E in secteurs:
    cs = comparer(H, E)
    lignes += [
        "SECTEUR " + nom,
        f"Dimensions : {len(H)} et {len(E)}",
        f"Nombre de cosinus : {len(cs)}"
    ]

    for i, c in enumerate(cs, 1):
        lignes.append(f"Cosinus principal {i} : {mp.nstr(c, 45)}")
        lignes.append(f"Défaut à 1           : {mp.nstr(1-c, 12)}")

    commun = sum(1 for c in cs if 1-c < mp.mpf("1e-25"))
    lignes.append(f"DIMENSION COMMUNE DETECTEE : {commun}")
    lignes.append("")

rapport = "\n".join(lignes)
print(rapport)
RAPPORT.write_text(rapport + "\n")
print("\nRapport enregistré :", RAPPORT)
