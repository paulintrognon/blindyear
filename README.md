# Blindyear

Un blind test musical : la page joue une vidéo YouTube sans montrer l'image, et peut révéler le titre, l'artiste et l'année.

**Jouer : https://paulintrognon.github.io/blindyear/** (il faut ajouter les paramètres ci-dessous)

## Paramètres de l'URL

| Paramètre | Obligatoire | Contenu |
| --- | --- | --- |
| `v` | oui | ID de la vidéo YouTube (11 caractères) |
| `t` | non | Seconde où la vidéo commence, par exemple `22` ou `22s` (0 par défaut) |
| `d` | non | Réponse encodée. Affiche un bouton à maintenir 1 seconde pour révéler la réponse, puis un bouton pour la cacher |

Exemple :
https://paulintrognon.github.io/blindyear/?v=iXQUu5Dti4g&d=U3RhaXJ3YXkgdG8gSGVhdmVuCkxlZCBaZXBwZWxpbgoxOTcx

## Encodage de `d`

Réponse : exactement 3 champs non vides, dans l'ordre titre, artiste, année, séparés par `\n` (sans `\n` final).

- Encoder : texte → octets UTF-8 → base64 → remplacer `+` par `-` et `/` par `_` → retirer les `=` finaux.
- Décoder : l'inverse. Si le résultat est invalide, la page n'affiche pas le bouton.

Exemple en Python :

```python
import base64
texte = "Stairway to Heaven\nLed Zeppelin\n1971"
d = base64.urlsafe_b64encode(texte.encode()).decode().rstrip("=")
# U3RhaXJ3YXkgdG8gSGVhdmVuCkxlZCBaZXBwZWxpbgoxOTcx
```

L'encodage évite de lire la réponse par accident, il ne la protège pas.

## Créer les liens

`liens.py` remplit la colonne `url` d'un CSV qui a les colonnes `id_youtube`, `titre`, `artiste`, `annee` et `url` :

```bash
python3 liens.py titres.csv
```

Une colonne facultative `debut` donne la seconde où la vidéo commence : elle devient `t` dans le lien.
