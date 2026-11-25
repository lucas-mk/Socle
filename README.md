# Socle

**Socle est le design system commun à tous les projets [Trame](https://github.com/lucas-mk/UX-Framing).** Il fixe la forme et le fonctionnement des composants d'interface (boutons, champs, alertes, tableaux…). Chaque projet lui donne l'apparence de sa marque avec une charte, sans toucher aux composants.

Ce dépôt est la **source officielle** de Socle : c'est ici, et seulement ici, que Socle évolue. Les projets en embarquent une copie d'une version donnée, qu'ils ne modifient pas.

---

## Ce que contient Socle

Le dossier `socle/` est exactement ce qui est copié dans un projet (`design-system/socle/`) :

| Fichier | Contenu |
|---------|---------|
| `socle/tokens.json` | Les valeurs de base : couleurs, polices, tailles, espacements, arrondis, ombres (format standard DTCG). Il déclare aussi la version de Socle, les groupes que la charte d'un projet a le droit de modifier, et les paires de couleurs dont le contraste est vérifié. |
| `socle/components.css` | Le code des composants, uniquement à base de ces valeurs (aucune couleur écrite en dur). |
| `socle/catalogue.md` | La liste des composants autorisés, avec leur rôle et leurs règles d'usage. C'est la liste fermée que l'IA et les garde-fous de Trame utilisent. |
| `socle/showcase.html` | La vitrine : tous les composants sur une page. |

Le reste du dépôt sert à le faire évoluer : `scripts/verifier.py` (contrôles), `build/` (aperçu généré), `CHANGELOG.md` (historique des versions).

## Voir Socle

```bash
python3 scripts/verifier.py
```

puis ouvre `socle/showcase.html` dans ton navigateur (double-clic). Tu vois Socle dans son apparence neutre, sans charte.

## Ce que la charte d'un projet peut changer, et ce qu'elle ne peut pas

| La charte peut modifier | La charte ne peut pas modifier |
|---|---|
| Couleurs, polices, graisses, arrondis, ombres, espacements | La taille minimale des zones cliquables (44 px), l'échelle de texte, la structure des composants, la liste des composants |

Cette liste est déclarée dans `socle/tokens.json` (`$extensions["trame.surchargeable"]`) et appliquée par Trame.

## Versions

Socle suit une numérotation **X.Y.Z** :

| Changement | Exemple | Version | Effet dans les projets |
|---|---|---|---|
| **Correctif** | Corriger un espacement, une règle d'usage mal formulée | Z (1.0.0 → 1.0.1) | Mise à jour sans risque |
| **Ajout** | Nouveau composant, nouvelle variante, nouveau token | Y (1.0.0 → 1.1.0) | Mise à jour sans risque : rien d'existant ne change |
| **Changement cassant** | Renommer ou supprimer un token ou une classe, changer les groupes modifiables par la charte | X (1.0.0 → 2.0.0) | À préparer : la charte ou les maquettes d'un projet peuvent devoir être adaptées |

Chaque version publiée a :
1. son numéro dans `socle/tokens.json` (`$extensions["trame.socle"].version`) ;
2. une entrée dans `CHANGELOG.md` qui dit ce qui change et, pour un changement cassant, quoi faire dans un projet ;
3. une étiquette Git `vX.Y.Z` (sur GitHub : « Releases », puis « Draft a new release »).

## Mettre à jour Socle dans un projet Trame

Dans le dossier du projet, en remplaçant `v1.1.0` par la version voulue :

```bash
git clone --depth 1 --branch v1.1.0 https://github.com/lucas-mk/Socle /tmp/socle
rm -rf design-system/socle
cp -r /tmp/socle/socle design-system/socle
python3 scripts/build_tokens.py
python3 scripts/build_manifest.py
```

Les deux derniers scripts régénèrent les fichiers du projet et signalent tout problème : une valeur de la charte qui n'existe plus dans Socle, un contraste devenu insuffisant. La charte du projet (`design-system/projet/`) n'est pas touchée.

Cette mise à jour se fait à la main : dans un projet, l'IA n'a pas le droit de modifier `design-system/socle/`.

## Faire évoluer Socle

Une évolution part souvent d'un projet : un composant manque, la décision est prise d'en faire une « évolution de Socle ». Elle se fait ici :

1. **Décrire le besoin** : quel composant ou quelle variante, pour quel usage, dans quel projet il est apparu.
2. **Ajouter le composant aux trois endroits** : `catalogue.md` (rôle et règles), `components.css` (uniquement des variables `var(--…)`), `showcase.html` (un exemple).
3. **Un nouveau token** ? L'ajouter dans `tokens.json`, avec ses paires de contraste s'il s'agit d'une couleur de texte ou de fond.
4. **Vérifier** : `python3 scripts/verifier.py` doit finir par « Prêt à publier ».
5. **Publier** : numéro de version, `CHANGELOG.md`, étiquette Git (voir Versions).
6. **Mettre à jour** les projets qui en ont besoin.

Avec Claude Code dans ce dépôt, il suffit de décrire l'évolution : les règles sont dans `CLAUDE.md`.

## Fiche en ligne

Une fiche consultable de Socle (couleurs, typographie, espacements, chaque composant avec son aperçu et ses règles) existe aussi sous forme d'artefact Claude. Elle ne se met pas à jour toute seule : elle se resynchronise à la demande depuis ce dépôt, après chaque nouvelle version.
