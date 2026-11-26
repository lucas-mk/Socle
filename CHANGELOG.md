# Historique des versions de Socle

Format : une section par version, la plus récente en haut. Pour un changement cassant, dire quoi faire dans un projet.

## 1.2.0 — 2026-11-26

Nouvelle apparence « douce et arrondie » (direction B), sans changement cassant : aucun token ni aucune classe renommés.

- **Couleurs** : prune comme couleur de marque (`color-primary`), gris légèrement teintés, nouveau token `color-page` pour le fond de page derrière les cartes.
- **Typographie** : Plus Jakarta Sans (chargée depuis Google Fonts, police système sans connexion), titres en extra-gras (`font-weight-extrabold`, nouveau), interlettrage resserré.
- **Formes** : arrondis plus généreux (8, 12, 20 px), boutons en pilule, ombres douces sur deux couches.
- **Icônes** : nouvelle classe `ui-icon` pour un SVG à trait (jeu conseillé : Lucide), utilisable dans les boutons, la navigation, les alertes, les erreurs, les états vides.
- **Nouveaux composants** : tailles de bouton (`ui-btn--sm`, `ui-btn--lg`), champ avec icône (`ui-input-group`), compteur (`ui-count`).
- **Retouches** : alertes avec icône et titre au lieu de la barre latérale, badges avec pastille, anneau de focus décalé, états de survol et d'appui, lignes de tableau surlignées au survol, squelette de chargement animé (coupé si l'utilisateur limite les animations), fil d'Ariane avec chevrons.
- 5 paires de contraste ajoutées (texte, texte secondaire et couleur de marque sur le fond de page et sur le fond de marque).

Dans un projet : mise à jour sans risque, mais l'apparence change. Si le projet a une charte (`design-system/projet/tokens.json`), ses couleurs et polices restent prioritaires ; vérifie le rendu dans la vitrine.

## 1.1.0 — 2026-11-25

Ajout de composants de base, sans changement cassant.

- **Formulaires** : boutons radio (`ui-radio`), groupe de choix avec sa question (`ui-fieldset`, `ui-legend`), interrupteur (`ui-switch`).
- **Navigation** : fil d'Ariane (`ui-breadcrumb`), indicateur d'étapes (`ui-steps`, `ui-step`, `ui-step--done`).
- Les cases à cocher et les radios prennent la couleur de la marque (`color-primary`) et une taille de 20 px.
- Nouvelle paire de contraste vérifiée : `color-success` sur `color-bg` (3:1, coche des étapes terminées).
- Vitrine : exemples ajoutés pour `ui-grid` et `ui-text-small`.

Dans un projet : mise à jour sans risque (procédure dans le README). Aucune charte ni maquette à adapter.

## 1.0.0 — 2026-11-25

Première version, extraite du kit Trame (`design-system/socle/`, commit `30784ed` de UX-Framing).

- 48 tokens : 19 couleurs, polices, 6 tailles de texte, 3 graisses, 2 interlignages, 8 espacements, 4 arrondis, 2 ombres, 2 dimensions.
- 45 classes `ui-*` : mise en page, contenus, boutons, formulaires, retours, données et navigation, annotations de maquette, accessibilité.
- Groupes modifiables par la charte d'un projet : couleurs, familles et graisses de police, arrondis, ombres, espacements.
- 13 paires de contraste vérifiées (4,5:1 pour le texte, 3:1 pour les bordures).

