from pathlib import Path

p = Path("INVARIANCE_H6_REFLEXION_ECHANGE_001.py")
print("Fichier créé :", p.resolve())
print("Taille :", p.stat().st_size, "octets")
