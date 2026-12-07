import re
import mpmath as mp
from pathlib import Path

mp.mp.dps = 50

BASE = Path("BASE_INTERSECTION_6_20261205_100444.txt")
MODES = Path("VECTEURS_PROPRES_H6_018.txt")

assert BASE.is_file(), f"Fichier absent : {BASE}"
assert MODES.is_file(), f"Fichier absent : {MODES}"

def parse_base(txt):
    parts = re.split(r"VECTEUR\s+(\d+)", txt)
    result = {}
    for k in range(1, len(parts), 2):
        n = int(parts[k])
        body = parts[k+1]
        v = [mp.mpf(0)] * 39
        for i, x in re.findall(
            r"(\d+)\s*:\s*([+-]?\d+(?:/\d+)?)", body
        ):
            a, b = (x.split("/") + ["1"])[:2]
            v[int(i)] = mp.mpf(a) / mp.mpf(b)
        result[n] = v
    return result

def parse_modes(txt, sector):
    body = txt.split("SECTEUR " + sector, 1)[1]
    body = re.split(r"SECTEUR\s+", body)[0]
    parts = re.split(r"Direction\s+(\d+)", body)
    result = {}
    for k in range(1, len(parts), 2):
        n = int(parts[k])
        block = parts[k+1]
        v = [mp.mpf(0)] * 39
        for i, x in re.findall(
            r"c\[(\d+)\]\s*=\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)",
            block
        ):
            v[int(i)] = mp.mpf(x)
        result[n] = v
    return result

def matrix_columns(vectors):
    return mp.matrix(39, len(vectors),
        lambda i,j: vectors[j][i])

def compare(label, h_vectors, e_vectors):
    Qh, Rh = mp.qr(matrix_columns(h_vectors))
    Qe, Re = mp.qr(matrix_columns(e_vectors))

    C = Qh.T * Qe
    gram = C.T * C
    vals, _ = mp.eigsy(gram)

    singular = sorted(
        [mp.sqrt(max(mp.mpf(0), x)) for x in vals],
        reverse=True
    )

    print("\n", label)
    print("Dimensions :", len(h_vectors), "et", len(e_vectors))
    for j, s in enumerate(singular, 1):
        print(f"Cosinus principal {j} :", mp.nstr(s, 35))
        print(f"Défaut à 1           :", mp.nstr(1-s, 12))

    dimension = sum(1-s < mp.mpf("1e-25") for s in singular)
    print("DIMENSION COMMUNE DETECTEE :", dimension)

base = parse_base(BASE.read_text())
modes = MODES.read_text()

neg = parse_modes(modes, "NEGATIF")
pos = parse_modes(modes, "POSITIF")

assert len(base) == 6, "La base H6 n'a pas 6 vecteurs"
assert len(neg) == 3, "Les 3 modes négatifs n'ont pas été lus"
assert len(pos) == 3, "Les 3 modes positifs n'ont pas été lus"

compare(
    "SECTEUR NEGATIF",
    [base[i] for i in (1,2,3,6)],
    [neg[i] for i in (1,2,3)]
)

compare(
    "SECTEUR POSITIF",
    [base[i] for i in (4,5)],
    [pos[i] for i in (1,2,3)]
)
