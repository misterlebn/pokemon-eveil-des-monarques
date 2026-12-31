# Pokémon : L'Éveil des Monarques

Aventure en 2,5D sur navigateur (WebGL 2) : 6 régions en 3D, personnages en pixels, 493 Pokémon et 72 formes régionales, captures en exploration, cinq Monarques aux combats tous différents, 10 grandes quêtes à étapes, 50 missions, un personnage à ton nom (femme ou homme), un rival, 16 intérieurs à visiter, 12 badges à gagner dans les villages, une Guilde et son Maître, une aventure en 6 chapitres contre la Team Rocket, une maison et un jardin à décorer, un champ, la pêche, des courses et des trésors cachés. Après l'histoire : revanches des Champions, souvenirs des Monarques et Tour de combat.

Version V00.34. Jouer : https://misterlebn.github.io/pokemon-eveil-des-monarques/ ou ouvrir `index.html` dans un navigateur récent, en gardant les dossiers `combat/` et `film/` à côté. Aucune installation.

- **Bouger** : ZQSD ou flèches, Maj (courir), Espace (agir ou sauter), X (rouler), C (s'accroupir), V (monture).
- **Capturer** : la souris vise, clic ou F lance la Ball. R change de Ball, B lance une baie, T change de baie. Au doigt, toucher le Pokémon.
- **Combattre** : talents, objets tenus, météo, statuts et attaques signature. Les 4 attaques et l'objet se choisissent dans le menu, Équipe.
- **Timing** : appuyer quand le cercle se ferme donne un petit bonus (coup critique, attaque mieux encaissée, capture critique). Rater ne coûte rien. Se coupe dans les options.
- **Au téléphone** : pouce sur la moitié gauche pour marcher, un grand bouton qui s'adapte, un bouton + pour le reste.
- **Champions** : un par village. Battre ses deux élèves, puis lui. Les badges sont dans le menu, Guilde.
- **Formes régionales** : Alola, Galar, Hisui, Paldea, et 17 formes propres à Orvane (types, talents et attaques différents). Filtre dans le Pokédex.
- **Capacités** : chaque Monarque apaisé en donne une (Éclate-Roc, Surf, Escalade, Vol). Vol : un Pokémon Vol. Escalade : une silhouette humaine. Surf : un Pokémon Eau qui ne vole pas.
- **Starters** : Arcko, Salamèche ou Tiplouf. Leur dernière évolution est une forme d'Orvane. Trois dresseurs (Mangrave, Fort Braise, Blancheval) l'échangent contre la forme classique, dans les deux sens.
- **Formes d'Orvane** : les 17 ont leurs propres détails dessinés et animés (cristaux de glace, lames d'acier, flammes, lanternes, arcs électriques)
- **Zarbi** : les 28 formes, avec leurs animations de combat. Chaque région a ses lettres, la fiche du Pokédex montre l'alphabet, et ! et ? ne sortent qu'une fois les 26 lettres trouvées
- **Fragments d'aurore** : 60 fragments cachés loin des chemins, dix par région. Ils tintent quand on approche. Chacun donne un point pour l'arbre d'aptitudes du menu : 25 bonus en cinq branches (capture, voyage, équipe, nature, courage), qu'on peut reprendre à tout moment
- **Le début** : la chambre à l'étage, maman, puis le Professeur Chen devant la fontaine. Maman suit l'aventure, soigne l'équipe et se retrouve au sud-ouest du village.
- **Les deux autres starters** : absents des hautes herbes ordinaires. Ils se cachent très loin, dans une seule zone chacun, à un seul moment de la journée. Rares, méfiants et difficiles à capturer.
- **Pension** : au sud-est de Clairval, bannière rose. Confier un mâle et une femelle du même groupe, ou un Métamorph, donne un œuf. Il éclot en marchant.
- **Sac** : menu, Sac. Tout l'inventaire, avec un bouton pour s'en servir.
- **Maison** : à acheter au sud de Clairval (15 000 ₽). Jardin, enclos et garde-robe dans le menu, Maison.
- **Intérieurs** : approcher d'une porte et appuyer sur Espace (labo, Guilde, école, phare, forge, auberge, sanctuaire...).
- **Parties** : six emplacements, sauvegarde automatique et bouton Sauvegarder dans le menu. Une nouvelle partie peut être aléatoire.
- **Coincé** : menu, Options, puis début de la zone ou Guilde.
- **Boutiques** : une maison à bannière bleue par village (point bleu sur la carte), un colporteur sur les chemins (point vert). Une petite étoile au sol signale tout ce qui se ramasse.
- **Musique** : 47 airs originaux joués par le jeu lui-même, selon la région, le village, la pièce, la grotte, le moyen de transport et l'adversaire.
- **Pas** : empreintes dans la neige, la boue, le sable et la cendre, poussière et bruits de pas selon le sol et l'allure.
- **Image** : la qualité s'adapte à la carte graphique. Options pour couper les beaux effets ou le flou de mouvement.
- **Difficulté** : Tranquille, Normale ou Corsée, dans les options.
- `combat/` : sprites de combat animés (Noir 2 et Blanc 2), chargés pendant le jeu. Option pour revenir aux sprites fixes.
- `src/` : code du jeu. `faire.sh` : construit `index.html`. `pack3.py` à `pack8.py`, `teinte.py` et `tuiles.py` : préparent les images (planches d'origine non fournies). `test/` : robots de test.

Jeu de fan non officiel, sans but commercial. Pokémon et les personnages associés appartiennent à Nintendo, Creatures Inc. et GAME FREAK. Sprites : Pokémon Essentials, PokeAPI, smogon/sprites et pret/pokeemerald. Petits sprites de Hisui et de Paldea : princess-phoenix, Ezerart, Wolfang62, DarkusShadow, Anarlaurendil, Lasse00, shaderr31, CarmaNekko et EduarPokeN. Animations d'attaque : planches de la communauté Pokémon Essentials (dont PRAS), planches RPG Maker XP et pack « Effect and Bullet 16x16 ».
