# Contexte pour les sessions Claude

Blind test à la Hitster pour l'EVG d'un ami. On scanne un QR code, la page joue la chanson sans l'image, les joueurs devinent le titre, l'artiste et surtout l'année, puis révèlent la réponse. La page et le format des liens sont décrits dans [README.md](README.md).

**Objectif :** 100 titres dans [titres.csv](titres.csv), puis un QR code par ligne à partir de la colonne `url`.

## Fichiers

- `index.html` : la page du jeu, servie par GitHub Pages depuis `main`.
- `titres.csv` : les titres de l'EVG. `must_have` vaut `true` pour les incontournables.
- `liens.py` : génère la colonne `url`. La colonne facultative `debut` donne la seconde où la vidéo commence.
- `prompt-direct.md` : le prompt du « live claude » (voir plus bas).

## Règles de travail avec l'utilisateur

- **C'est lui qui choisit les titres.** « Mets X », « X => OK » ou « go » vaut accord : chercher l'ID, vérifier, ajouter, pousser. « Bonne idée » ou « ça pourrait marcher » n'est pas un accord. Sans accord, ne rien écrire dans le CSV.
- **Quand il cherche des idées**, proposer une vingtaine de titres variés, groupés par année ou par style, avec titre, artiste, année et une remarque courte (« titre facile », « instrumental », « entendu dans tel film »). Vérifier les années avant de proposer, et signaler celles qui ne le sont pas. Finir par deux ou trois préférés. Ne pas chercher d'ID à ce stade.
- **Ne pas reproposer** un titre de la liste « Déjà proposés » plus bas, et y ajouter les nouveaux.
- **S'il cite un artiste, un style ou une année**, proposer là-dessus seulement. Si rien ne lui plaît, changer franchement de registre.
- **Combler d'abord les années vides.** Au plus trois titres par année et deux par artiste. Objectif indicatif pour 100 titres : avant 1950 : 5, 50s : 4, 60s : 10, 70s : 14, 80s : 18, 90s : 18, 2000s : 14, 2010s : 10, 2020s : 7.
- **Goûts :** rock et metal, mais aussi tubes festifs et kitsch, musiques de films, Disney, jeux vidéo, un peu de disco, peu de rap. Connu en France, sans être le choix le plus évident. Pas de chansons sexistes ni de textes sexuels dégradants, même pour l'EVG.
- **Titre pas trop évident :** éviter les chansons dont le refrain ou les premiers mots donnent le titre. Préférer les instrumentaux et les titres absents des paroles ou à peine audibles. Il accepte des exceptions quand la chanson est très festive ou que l'artiste est difficile à trouver.
- **Pas d'intro trop longue ni de texte parlé au début :** utiliser `debut` pour commencer au bon moment.
- **Film, série ou jeu dans le titre**, entre parenthèses : *Wet Hands (Minecraft)*.
- **Films et jeux vidéo :** seulement des classiques grand public. Pas d'animés, de *League of Legends* ni de chansons de niche d'internet : il ne les connaît pas. *Diggy Diggy Hole* a été écartée pour la même raison.
- **Année = première sortie** de cette version (première représentation pour le classique). Pour un film doublé, c'est l'année de la version française : *Je suis ton ami (Toy Story)* compte pour 1996. YouTube affiche souvent l'année d'une réédition : vérifier sur une autre source.
- **Noter les règles et décisions ici**, pas dans la mémoire de Claude : une autre IA peut reprendre le projet.
- **Il valide chaque titre à l'oreille :** lui donner le lien `?v=ID` (avec `&t=` si besoin) après chaque ajout. Inutile de lancer la vidéo dans le jeu avant.

## Ajouter un titre

1. Trouver plusieurs ID de l'audio studio officiel, de préférence sur la chaîne « Artiste - Topic ». Ne jamais donner un ID de mémoire. Éviter les lives, remix et reprises.
2. Vérifier que la vidéo peut être jouée hors de YouTube : beaucoup sont bloquées (erreur 150), et oEmbed ne le détecte pas. La page `https://www.youtube.com/embed/ID`, demandée avec l'en-tête `Referer: https://paulintrognon.github.io/`, contient `previewPlayabilityStatus` : `OK` ou `UNPLAYABLE`. C'est ce que fait la commande `verifier` du script de `prompt-direct.md`.
3. Ajouter la ligne avec `url` vide, puis lancer `python3 liens.py titres.csv`.
4. Vérifier que les ID sont uniques, faire un commit de `titres.csv` et pousser.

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

- 85 titres. Il en reste 15 à trouver.
- Années vides depuis 1960 : 1960, 1965, 1966, 1968, 1969, 2020, 2022, 2023.
- Les 7 autres places sont libres : coups de cœur, et pour équilibrer (suggestion de Claude) du français, du disco et un peu de rap. Rock et metal font déjà plus d'un tiers de la liste.
- Années déjà à trois titres : 1973, 1978, 1984.
- À valider à l'oreille : *Bienvenue à Halloween*.

**À trancher par l'utilisateur**

- Pokémon : garder « Jean-Marc Anthony Kabeya » comme artiste affiché, ou mettre « Générique TV » ?
- *...And Justice for All* : faut-il sauter une partie de l'intro avec `debut` ?

**À savoir**

- Vidéos non officielles, qui peuvent disparaître. ID de secours quand il y en a :
  - *Pokémon* : `7bQlurgXkUI`, `lQOEhxTZbz8`
  - *Comme des connards* : `rBtWiKhVxGw`
  - *Gerudo Valley* : `mxV7v26eKHA`, `0hEYvdMoF2g`
  - *Yakety Sax* : `lAJB6HsYiNA` (version de 1963, moins connue)
  - *Ainsi parlait Zarathoustra* : `mNGpQskmqlU` (sans `debut`)
  - *Killer Queen* : `qlCpcQToJ4Y`
  - *Still Alive* : `bwVFq_-ElVw`, `CkAUOdRJEpY`
  - *Cruella d'Enfer* : `gcjmv9kXrNA`
- *Through the Fire and Flames* : sortie le 28 décembre 2005 au Japon, en janvier 2006 ailleurs.
- Une vidéo peut rester bloquée 30 secondes ou plus au lancement, sans doute à cause d'une pub.
- Retester tous les liens avant d'imprimer les QR codes, puis quelques jours avant l'EVG.
- Sur téléphone, il faut souvent toucher l'écran pour lancer le son : le navigateur bloque l'autoplay. C'est accepté.

## Déjà proposés

Titres non retenus. Ne pas les reproposer, sauf s'il en reparle.

- **Écartés par l'utilisateur :** *Stairway to Heaven* et *I Was Made for Lovin' You* (trop faciles), *For Whom the Bell Tolls* (remplacée), *One* de Metallica (intro trop longue), *Orange mécanique* (1971), *Isabelle a les yeux bleus*, Les Inconnus, Indochine, *Diggy Diggy Hole*.
- **Écartés car sexistes ou dégradants :** *Short Dick Man*, *Max Don't Have Sex with Your Ex*, *My Humps*, *Pussy*, *Death to All but Metal*, *Viens voir le docteur*.
- **Retenus un temps, jamais ajoutés :** *Boléro*, *O Fortuna*, *Valse de Mascarade*, *La Danse du sabre*, *Hoe-Down*.
- **Avant 1970 :** Sing Sing Sing, Take Five, Psychose, Les Sept Mercenaires, Apache, Green Onions, Les Tontons flingueurs, La danse de Zorba, Chapeau melon et bottes de cuir, Les Élucubrations d'Antoine, The Ecstasy of Gold, For What It's Worth, A Day in the Life, San Francisco, White Rabbit, All Along the Watchtower, Sympathy for the Devil, Space Oddity, Bibbidi-Bobbidi-Boo, Il en faut peu pour être heureux.
- **Années 70 :** War Pigs, Paranoid, Baba O'Riley, Black Dog, Amicalement vôtre, Le Grand Blond, Rabbi Jacob, La Grange, Rockcollection, Gonna Fly Now, Oxygène IV, Magic Fly, Cantina Band, Halloween, Sultans of Swing, Chi Mai, Le Blues du businessman, Rapper's Delight, Tout le monde veut devenir un cat, Popcorn, Le Parrain, Superstition, Highway Star, Salut les amoureux, Dueling Banjos, Frankenstein, Supernaut, Tumbling Dice, Virginia Plain, Heart of Gold, Whiskey in the Jar, Easy Livin', Soul Makossa, Papa Was a Rollin' Stone, Les Rues de San Francisco, Stuck in the Middle with You, Walk on the Wild Side, Perfect Day, Smoke on the Water, Children of the Revolution, Starman, Crocodile Rock, Rocket Man, I Can See Clearly Now, Lean on Me, Brandy, Amazing Grace, Comme ils disent, On ira tous au paradis, Le Lac Majeur, Taka takata, Qui saura, Une belle histoire, Il y a du soleil sur la France, La Petite Maison dans la prairie, Les Mots bleus, Emmanuelle, Lady Marmalade, Seven Seas of Rhye, Stone Cold Crazy, Le Zizi, Wish You Were Here, Bohemian Rhapsody, L'Été indien, Symptom of the Universe, December 1963, You Sexy Thing, Kashmir, Detroit Rock City, Cette année-là, The Logical Song, Don't Stop 'Til You Get Enough, La Bombe humaine, Fait divers, J'suis parti de chez mes parents, Crache ton venin, Escape (The Piña Colada Song), Good Times, Gotta Go Home, Laissez-moi danser, Spacer, Boogie Wonderland, Train in Vain, Coup de tête, Aux armes et cætera, One Step Beyond, Boys Don't Cry, Sure Know Something.
- **Années 80, rock et metal :** Heaven and Hell, Mr. Crowley, Crazy Train, Phantom of the Opera, Antisocial, Breaking the Law, Ace of Spades, The Zoo, Hells Bells, Au cœur de la nuit, Hallowed Be Thy Name, The Number of the Beast, Run to the Hills, You've Got Another Thing Comin', Electric Eye, No One Like You, I Love It Loud, Fast as a Shark, Metal Heart, Home Sweet Home, Madhouse, Wild Child, Close to Me, Lullaby, Just Like Heaven, How Soon Is Now?, Raining Blood, Orion, Harvester of Sorrow, Patience, South of Heaven, Cult of Personality, Mother, Kings of Metal, Mala Vida, Flash, Don't Stand So Close to Me, Call Me, Once in a Lifetime, Whip It, Ashes to Ashes, Games Without Frontiers.
- **Années 80, films, séries et jeux :** Marche impériale, Indiana Jones, E.T., Les Chariots de feu, Blade Runner, Magnum, Conan le Barbare, La Chèvre, K 2000, L'Agence tous risques, Terminator, Retour vers le futur, MacGyver, Out of Africa, Top Gun Anthem, Beetlejuice, Le Grand Bleu, La Soupe aux choux, Questions pour un champion, Reality, Peter Gunn Theme, Super Mario Bros., Tetris, Sous l'océan.
- **Années 80, autres :** Couleur menthe à l'eau, Les Lacs du Connemara, Quatrième rendez-vous, Smalltown Boy, French Kiss, Redemption Song, Smooth Criminal, Yeke Yeke, Veiller tard, Can You Feel It, Upside Down, Give Me the Night, I'm Coming Out, Rapture, 9 to 5, Fade to Grey, La Salsa du démon, Dans mon H.L.M., Gaby oh Gaby, Amoureux solitaires, Last Night a D.J. Saved My Life, Wanna Be Startin' Somethin', Tarzan Boy, Maria Magdalena, Cheri Cheri Lady, You Can Win If You Want, Into the Groove, Ti sento, Bolero (Fancy), L'estate sta finendo, Part-Time Lover, Party All the Time, Slave to the Rhythm, Frankie, Say I'm Your Number One, Rhythm of the Night, Conga, 19, Rock Me Amadeus, Partenaire particulier, Tchiki Boum, L'Aziza, Johnny Johnny, Les Bêtises, Macumba, A Little Respect, Good Life, Nuit de folie, Tom's Diner, 3e sexe, Blue Monday, Rockit, Orinoco Flow, Noir et blanc, The Message, Sirius, Fairytale of New York, SOS d'un terrien en détresse, Tous les cris les SOS, La Ballade de Jim.
- **Années 90 :** Fort Boyard, Green Hill Zone, Sweet Lullaby, La Corrida, Sabotage, Basket Case, Insomnia, Brain Stew, Song 2, Tubthumping, The Kids Aren't Alright, Mission: Impossible, Flat Beat, Born Slippy, Lovefool, Until It Sleeps, King Nothing, Hero of the Day, Closer, Hurt, March of the Pigs, Blind, I'm Broken, Come Out and Play, Black Hole Sun, Glory Box, Girls & Boys, Scatman, Cotton Eye Joe, Regulate, Nouveau Western, La Carioca, Lunchbox, Get Your Gunn, Sweet Dreams (Marilyn Manson), The Beautiful People, Roots Bloody Roots, Bulls on Parade, Popular, Tomb Raider, Dire Dire Docks, Pokémon Rouge et Bleu, Grabbag, Firestarter, No Good, No Diggity, Ready or Not, Wannabe, Aïcha, Hyper Hyper, Eins Zwei Polizei, Think About the Way, All I Want for Christmas Is You, L'Histoire de la vie, Hakuna Matata, Je voudrais déjà être roi, Soyez prêtes, L'amour brille sous les étoiles, Les Cloches de Notre-Dame, Rien qu'un jour, Infernal, C'est la fête, Prince Ali, De zéro en héros, Chacun sa route, 7 Seconds, Ma petite entreprise, Urgences, Freed from Desire, Pony, Partir un jour, Tic Tic Tac, Coco Jamboo, Seven Days and One Week, Con te partirò, Alane, Love Is All Around, I'll Make Love to You, Forrest Gump, Terra's Theme, Stargate, Buddy Holly, Hallelujah, Live Forever, Inside, Always, Streets of Philadelphia, I'll Stand by You, Stay, Juste quelqu'un de bien, Zombie, Monkey Island, Guile's Theme, At Doom's Gate, Aquatic Ambiance, Hell March, One-Winged Angel, Age of Empires II.
- **Années 2000 :** Cochise, The Scientist, The Hell Song, Rohan, Spider-Man, In the House – In a Heartbeat, Across the Stars, GTA Vice City, Battlefield 1942, Delfino Plaza, Manhattan-Kaboul, Ketchup Song, Les Sims, Halo, GTA San Andreas, chaîne Mii, Ezio's Family, I Write Sins Not Tragedies, Dirty Harry, B.Y.O.B., Question!, Bat Country, Juicebox, Munich, Kaamelott, How I Met Your Mother, The Office, Prison Break, Battle of the Heroes, The Wings, Caravane, J'traîne des pieds, Quatre murs et un toit, Tripping, Axel F, Waters of Nazareth, What Else Is There?, Primo Victoria, Benzin, Feel Good Inc., Hung Up, Love Generation, Pump It, Big City Life, Psychosocial, Inside the Fire, Indestructible, Twilight of the Thunder God, Inis Mona, Captain Morgan's Revenge, Waking the Demon, Vacuity, All Nightmare Long, The Day That Never Comes, Pjanoo, Day 'n' Nite, Sex on Fire, Poker Face, Toi + Moi, Changement, Human, Time to Pretend, Dog Days Are Over, We Are the People, Live Your Life, Single Ladies, I Kissed a Girl, Black and Gold, Comme des enfants, Soviet Connection, Coconut Mall, Super Smash Bros. Brawl, Still Alive (Mirror's Edge), Wrath of the Lich King, Intro (The xx), Alors on danse, Ça m'énerve, Stereo Love, Lisztomania.
- **Depuis 2010 :** Sweden (Minecraft), Lux Æterna, Ne parlons pas de Bruno.
