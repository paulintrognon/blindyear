# Contexte pour les sessions Claude

Blind test à la Hitster pour l'EVG d'un ami. On scanne un QR code, la page joue la chanson sans l'image, les joueurs devinent le titre, l'artiste et surtout l'année, puis révèlent la réponse. La page et le format des liens sont décrits dans [README.md](README.md).

**Objectif :** 100 titres dans [titres.csv](titres.csv), puis un QR code par ligne à partir de la colonne `url`.

## Fichiers

- `index.html` : la page du jeu, servie par GitHub Pages depuis `main`.
- `titres.csv` : les titres de l'EVG. `must_have` vaut `true` pour les incontournables.
- `liens.py` : génère la colonne `url`.
- `prompt-direct.md` : le prompt du « live claude » (voir plus bas).

## Règles de travail avec l'utilisateur

- **C'est lui qui choisit les titres.** « Mets X », ou « ok pour X » en réponse à « laquelle je mets ? », vaut accord : chercher l'ID, tester, ajouter. Sinon, ne rien écrire dans le CSV.
- **Quand il cherche des idées**, proposer 20 titres à la fois, de styles et d'années variés, sans s'enfermer dans des artistes précis ni dans une année. Il en retient certains, puis on propose 20 nouveaux titres, et ainsi de suite. Donner seulement titre, artiste et année, sans chercher d'ID. Ne pas reproposer un titre déjà proposé.
- **S'il cite un artiste**, mettre le lot en pause et proposer des titres de cet artiste seulement, avec leur année, puis reprendre les lots.
- **Équilibre par décennie, pas un titre par an.** On ne cherche par année qu'à la fin, pour combler les trous. Objectif indicatif pour 100 titres : avant 1950 : 5, 50s : 4, 60s : 10, 70s : 14, 80s : 18, 90s : 18, 2000s : 14, 2010s : 10, 2020s : 7.
- **Goûts :** rock et metal, plus des tubes de tous styles. Connu en France, mais pas le choix le plus évident. Peu de rap.
- **Titre pas chanté de façon évidente :** éviter les chansons dont le refrain ou les premiers mots donnent le titre, le défi devient trop simple. Préférer les instrumentaux et les titres absents des paroles ou à peine audibles.
- **Films et jeux vidéo :** seulement des classiques grand public. Pas d'animés, de *League of Legends* ni de chansons de niche d'internet : il ne les connaît pas. *Diggy Diggy Hole* a été écartée pour la même raison.
- **Année = première sortie** de cette version (première représentation pour le classique). YouTube affiche souvent l'année d'une réédition : vérifier sur une autre source.
- **Noter les règles et décisions ici**, pas dans la mémoire de Claude : une autre IA peut reprendre le projet.
- Il complétera la liste lui-même au début. Claude ne complète jusqu'à 100 que quand il le demande.

## Ajouter un titre

1. Trouver plusieurs ID de l'audio studio officiel, de préférence sur la chaîne « Artiste - Topic ». Ne jamais donner un ID de mémoire. Éviter les lives, remix et reprises.
2. Vérifier que la vidéo peut être jouée hors de YouTube : beaucoup sont bloquées (erreur 150), et oEmbed ne le détecte pas. La page `https://www.youtube.com/embed/ID`, demandée avec l'en-tête `Referer: https://paulintrognon.github.io/`, contient `previewPlayabilityStatus` : `OK` ou `UNPLAYABLE`. C'est ce que fait la commande `verifier` du script de `prompt-direct.md`.
3. Ajouter la ligne avec `url` vide, puis lancer `python3 liens.py titres.csv`.

Si YouTube affiche un CAPTCHA, espacer les requêtes, ne pas le contourner.

## Les trois façons de jouer

- **EVG :** les QR codes de `titres.csv`, scannés avec un téléphone.
- **PC only :** le « live claude ». Claude donne les liens, et tout se passe sur le PC : on clique, on écoute, on révèle. Ni QR code ni téléphone.
- **Tel only (idée, pas commencé) :** sans Claude pendant la partie. Le PC prépare une grande réserve, publiée encodée dans `reserve.json` sur GitHub Pages. La page, ouverte avec `?direct`, tire une chanson au hasard, propose un bouton « Suivante » et retient les chansons jouées dans le `localStorage`.

## Le « live claude » (PC only)

C'est le nom que l'utilisateur donne au jeu en direct avec Claude, un mode à part pour tester le concept sans attendre les 100 titres ni les QR codes. On colle `prompt-direct.md` dans une session neuve, on écrit « go » ou « suivant », et l'agent répond par un lien, sans rien d'autre.

- **Aucun spoil :** l'agent qui parle au joueur ne connaît pas les chansons. Des sous-agents les cherchent et les rangent dans une réserve (`/tmp/blindyear-direct/reserve.json`), et un script en tire une au hasard. Ne jamais afficher le contenu de la réserve à l'utilisateur : il joue aussi.
- **Titres exclus :** le script lit `titres.csv` sur GitHub, pour ne pas jouer un titre de l'EVG. Il faut donc pousser le CSV après chaque changement.
- **Goûts :** les préparateurs s'inspirent de `titres.csv` sans reprendre ses titres, avec au plus 2 chansons sur 8 d'un artiste ou d'un univers de la liste. Le prompt ne cite aucun genre, à la demande de l'utilisateur. Les préparateurs se partagent les décennies.
- **Il faut** un agent qui lance des scripts, utilise des sous-agents et accède à YouTube.
- **Onglets :** chaque lien peut ouvrir un nouvel onglet. Une chanson qui démarre met en pause celles des autres onglets du même navigateur.
- **Écran visible par tous :** ne pas ouvrir le détail des sous-agents pendant la partie, les titres y apparaissent.
- **Testé :** le script, et un sous-agent qui a préparé 4 chansons. **Pas testé :** une partie complète. Un premier essai est prévu le soir du 31 décembre 2026 ; demander à l'utilisateur ce qui était trop facile ou trop dur.

## Où on en est (31 décembre 2026)

- 42 titres. Les années 2010 ont un titre par année.
- Années encore vides :
  - 60s : toutes sauf 1962
  - 70s : toutes sauf 1977 et 1978
  - 80s : toutes sauf 1981, 1984 et 1986
  - 90s : 1994, 1995, 1996, 1997
  - 2000s : 2005, 2008, 2009
  - 2020s : 2020, 2022, 2023, en pause à sa demande
- En cours : lots de 20 propositions, en priorité pour les années 60, 70, 80 et 90, les plus loin de l'objectif.

**À trancher par l'utilisateur**

- Pokémon : garder « Jean-Marc Anthony Kabeya » comme artiste affiché, ou mettre « Générique TV » ?
- Écartée car trop simple : *Stairway to Heaven*.
- Titres retenus un temps, jamais ajoutés : *Boléro*, *O Fortuna*, *Valse de Mascarade*, *La Danse du sabre*, *Hoe-Down*.

**À savoir**

- *Pokémon* et *Comme des connards* viennent de vidéos non officielles, qui peuvent disparaître.
- Retester tous les liens avant d'imprimer les QR codes, puis quelques jours avant l'EVG.
- Sur téléphone, il faut souvent toucher l'écran pour lancer le son : le navigateur bloque l'autoplay. C'est accepté.
