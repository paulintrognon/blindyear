#!/usr/bin/env python3
"""Remplit la colonne url d'un CSV à partir de id_youtube, titre, artiste et annee.

La colonne facultative debut donne la seconde où la vidéo commence.

Usage : python3 liens.py titres.csv
"""
import base64
import csv
import os
import re
import sys

BASE_URL = "https://paulintrognon.github.io/blindyear/"
REQUIRED = ("id_youtube", "titre", "artiste", "annee")


def link(row):
    answer = "\n".join((row["titre"], row["artiste"], row["annee"]))
    d = base64.urlsafe_b64encode(answer.encode()).decode().rstrip("=")
    t = f"&t={row['debut']}" if row.get("debut") else ""
    return f"{BASE_URL}?v={row['id_youtube']}{t}&d={d}"


if len(sys.argv) != 2:
    sys.exit(__doc__)
path = sys.argv[1]

with open(path, encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames or []
    missing = [name for name in (*REQUIRED, "url") if name not in fieldnames]
    if missing:
        sys.exit(f"Colonnes manquantes : {', '.join(missing)}")
    rows = []
    for row in reader:
        if None in row or None in row.values():
            sys.exit(f"Ligne {reader.line_num} : nombre de colonnes incorrect (virgule sans guillemets ?)")
        if not all(row[name] for name in REQUIRED):
            sys.exit(f"Ligne {reader.line_num} : champ obligatoire vide")
        if row.get("debut") and not re.fullmatch("[0-9]+", row["debut"]):
            sys.exit(f"Ligne {reader.line_num} : debut doit être un nombre entier de secondes")
        row["url"] = link(row)
        rows.append(row)

# Le CSV n'est remplacé qu'une fois le nouveau fichier écrit en entier.
tmp = path + ".tmp"
with open(tmp, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
os.replace(tmp, path)
