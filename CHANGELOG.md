# Historique des versions de Socle

Format : une section par version, la plus récente en haut. Pour un changement cassant, dire quoi faire dans un projet.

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

