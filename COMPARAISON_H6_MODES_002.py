from pathlib import Path
import re
import mpmath as mp

mp.mp.dps = 60

BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
MODES = Path("VECTEURS_PROPRES_H6_018.txt")
RAPPORT = Path("COMPARAISON_H6_MODES_002.txt")

assert BASE.is_file(), f"Fichier absent : {BASE}"
assert MODES.is_file(), f"Fichier absent : {MODES}"
assert not RAPPORT.exists(), f"Rapport déjà existant : {RAPPORT}"

def lire_base():
    txt = BASE.read_text()
    vecteurs = {}
    courant = None

    for ligne in txt.splitlines():
        m = re.search(r"VECTEUR\s+(\d+)", ligne)
        if m:
            courant = int(m.group(1))
            vecteurs[courant] = [mp.mpf("0") for _ in range(39)]
            continue

        if courant is not None:
            m = re.search(
                r"(\d+)\s*:\s*([+-]?\d+(?:/\d+)?)", ligne
            )
            if m:
                i = int(m.group(1))
                valeur = m.group(2)
                if "/" in valeur:
                    a, b = valeur.split("/")
                    vecteurs[courant][i] = mp.mpf(a) / mp.mpf(b)
                else:
                    vecteurs[courant][i] = mp.mpf(valeur)

    assert sorted(vecteurs) == [1, 2, 3, 4, 5, 6], (
        "Les six vecteurs de la base n'ont pas été lus."
    )
    return vecteurs

def lire_modes():
    txt = MODES.read_text()
    resultats = {"NEGATIF": [], "POSITIF": []}

    for secteur in resultats:
        morceaux = re.split(
            r"SECTEUR\s+(?:NEGATIF|POSITIF)",
            txt
        )
        position = txt.find("SECTEUR " + secteur)
        assert position >= 0, f"Secteur absent : {secteur}"

        suivant = re.search(
            r"SECTEUR\s+(?:NEGATIF|POSITIF)",
            txt[position + len("SECTEUR " + secteur):]
        )
        fin = (
            position + len("SECTEUR " + secteur) + suivant.start()
            if suivant else len(txt)
        )
        bloc = txt[position:fin]

        directions = re.split(r"DIRECTION\s+(\d+)", bloc)
        for k in range(1, len(directions), 2):
            corps = directions[k + 1]
            v = [mp.mpf("0") for _ in range(39)]

            for m in re.finditer(
                r"c\[(\d+)\]\s*=\s*"
                r"([+-]?(?:\d+(?:\.\d*)?|\.\d+)"
                r"(?:[eE][+-]?\d+)?)",
                corps
            ):
                i = int(m.group(1))
                v[i] = mp.mpf(m.group(2))

            assert any(x != 0 for x in v), (
                f"Direction vide : {secteur} {directions[k]}"
            )
            resultats[secteur].append(v)

    assert len(resultats["NEGATIF"]) == 3
    assert len(resultats["POSITIF"]) == 3
    return resultats

def orthonormaliser(vecteurs):
    # Matrice 39 x n : les vecteurs sont les colonnes.
    A = mp.matrix(39, len(vecteurs))
    for j, v in enumerate(vecteurs):
        for i in range(39):
            A[i,j] = v[i]

    # QR économique : seules les n premières colonnes de Q.
    Q, R = mp.qr(A)
    n = len(vecteurs)
    Qe = mp.matrix(39, n)

    for i in range(39):
        for j in range(n):
            Qe[i,j] = Q[i,j]

    return Qe

def cosinus_principaux(base, modes):
    QH = orthonormaliser(base)
    QE = orthonormaliser(modes)

    C = QH.T * QE
    valeurs = mp.eigsy(C.T * C, eigvals_only=True)

    # Il y a min(dimensions) valeurs propres.
    n = min(len(base), len(modes))
    valeurs = list(valeurs)[-n:]
    cosinus = [mp.sqrt(max(mp.mpf(0), min(mp.mpf(1), x)))
               for x in valeurs]
    cosinus.sort(reverse=True)
    return cosinus

base = lire_base()
modes = lire_modes()

secteurs = {
    "NEGATIF": ([base[1], base[2], base[3], base[6]],
                modes["NEGATIF"]),
    "POSITIF": ([base[4], base[5]],
                modes["POSITIF"])
}

lignes = []
lignes.append("COMPARAISON H6 / MODES PROPRES")
lignes.append("Précision mpmath : 60 chiffres")
lignes.append("")

for nom, (H, E) in secteurs.items():
    cosinus = cosinus_principaux(H, E)
    lignes.append("SECTEUR " + nom)
    lignes.append(f"Dimensions : {len(H)} et {len(E)}")
    lignes.append(f"Nombre de cosinus : {len(cosinus)}")

    for i, c in enumerate(cosinus, 1):
        lignes.append(f"Cosinus principal {i} : {mp.nstr(c, 45)}")
        lignes.append(f"Défaut à 1           : {mp.nstr(1-c, 12)}")

    seuil = mp.mpf("1e-25")
    commun = sum(1 for c in cosinus if 1-c < seuil)
    lignes.append(f"DIMENSION COMMUNE DETECTEE : {commun}")
    lignes.append("")

rapport = "\n".join(lignes)
print(rapport)
RAPPORT.write_text(rapport + "\n")
print("\nRapport enregistré :", RAPPORT)
