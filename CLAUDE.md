# Socle — instructions pour Claude

Ce dépôt est la source officielle de Socle, le design system commun aux projets Trame UX. Ici, et seulement ici, tu peux modifier Socle.

## Langue
Converse en français. Documentation et commentaires en français.

## Ce qui est livré
Le dossier `socle/` est copié tel quel dans les projets (`design-system/socle/`). Ses chemins relatifs doivent continuer à fonctionner à cet endroit : la vitrine charge `../build/tokens.css`, puis `components.css`, puis `../projet/components.css`.

## Règles
- **Trois endroits pour un composant** : `catalogue.md` (classe, rôle, règles), `components.css`, `showcase.html` (un exemple). Une classe absente de l'un des trois est une erreur ou une alerte de `scripts/verifier.py`.
- **Classes préfixées `ui-`**, modificateurs en `ui-nom--variante`.
- **Aucune valeur en dur** dans `components.css` : uniquement `var(--…)` de `tokens.json`. Un besoin sans token devient un nouveau token.
- **Accessibilité** : zones cliquables d'au moins `size-target-min`, focus visible, contraste texte 4,5:1 et bordures interactives 3:1. Toute nouvelle couleur de texte ou de fond a sa paire dans `$extensions["trame.contrastes"]`. Ne jamais baisser un seuil.
- **Ne pas renommer ni supprimer** un token ou une classe sans me prévenir : c'est un changement cassant (version majeure), qui peut casser la charte ou les maquettes des projets.
- **Groupes modifiables par la charte** (`$extensions["trame.surchargeable"]`) : n'y touche pas sans mon accord explicite.
- `build/` est généré : ne le modifie pas à la main.

## Avant de proposer une version
1. Lance `python3 scripts/verifier.py` : il doit finir par « Prêt à publier ».
2. Propose le numéro (correctif, ajout ou changement cassant : voir README, section Versions) et j'arbitre.
3. Mets à jour `$extensions["trame.socle"].version` dans `socle/tokens.json` et ajoute l'entrée dans `CHANGELOG.md` (avec, pour un changement cassant, quoi faire dans un projet).
4. Rappelle-moi de créer l'étiquette `vX.Y.Z` sur GitHub.
