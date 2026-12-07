from pathlib import Path
import re
import mpmath as mp

mp.mp.dps = 60

BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
MODES = Path("VECTEURS_PROPRES_H6_018.txt")
RAPPORT = Path("COMPARAISON_H6_MODES_003.txt")

assert BASE.is_file(), f"Fichier absent : {BASE}"
assert MODES.is_file(), f"Fichier absent : {MODES}"
assert not RAPPORT.exists(), f"Rapport déjà existant : {RAPPORT}"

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
            m = re.search(
                r"(\d+)\s*:\s*([+-]?\d+(?:/\d+)?)", ligne
            )
            if m:
                i = int(m.group(1))
                a = m.group(2)
                if "/" in a:
                    p, q = a.split("/")
                    V[courant][i] = mp.mpf(p) / mp.mpf(q)
                else:
                    V[courant][i] = mp.mpf(a)

    assert sorted(V) == [1, 2, 3, 4, 5, 6], (
        f"Vecteurs de base lus : {sorted(V)}"
    )
    return V

def lire_modes():
    txt = MODES.read_text()
    resultats = {"NEGATIF": [], "POSITIF": []}

    secteur = None
    courant = None
    vecteur = None

    for ligne in txt.splitlines():
        haut = ligne.upper()

        if "SECTEUR NEGATIF" in haut:
            secteur = "NEGATIF"
            courant = None
            vecteur = None
            continue

        if "SECTEUR POSITIF" in haut:
            secteur = "POSITIF"
            courant = None
            vecteur = None
            continue

        if secteur is None:
            continue

        # Début d'une direction : ligne contenant DIRECTION.
        if re.search(r"DIRECTION\s+\d+", haut):
            if vecteur is not None and any(x != 0 for x in vecteur):
                resultats[secteur].append(vecteur)
            vecteur = [mp.mpf(0)] * 39
            courant = True
            continue

        # Certains rapports n'ont pas de titre DIRECTION :
        # on démarre un vecteur à la première ligne c[i].
        m = re.search(
            r"c\[(\d+)\]\s*=\s*"
            r"([+-]?(?:\d+(?:\.\d*)?|\.\d+)"
            r"(?:[eE][+-]?\d+)?)",
            ligne
        )

        if m:
            if vecteur is None:
                vecteur = [mp.mpf(0)] * 39
                courant = True

            i = int(m.group(1))
            vecteur[i] = mp.mpf(m.group(2))

    if vecteur is not None and any(x != 0 for x in vecteur):
        resultats[secteur].append(vecteur)

    print("Directions lues négatives :", len(resultats["NEGATIF"]))
    print("Directions lues positives :", len(resultats["POSITIF"]))

    assert len(resultats["NEGATIF"]) == 3, (
        "Le fichier ne fournit pas exactement 3 directions négatives."
    )
    assert len(resultats["POSITIF"]) == 3, (
        "Le fichier ne fournit pas exactement 3 directions positives."
    )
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
    cosinus = [
        mp.sqrt(max(mp.mpf(0), min(mp.mpf(1), x)))
        for x in valeurs
    ]
    return sorted(cosinus, reverse=True)

base = lire_base()
modes = lire_modes()

secteurs = [
    ("NEGATIF", [base[i] for i in (1, 2, 3, 6)],
     modes["NEGATIF"]),
    ("POSITIF", [base[i] for i in (4, 5)],
     modes["POSITIF"])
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
