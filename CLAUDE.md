# Règles de travail (Claude)

## Pull requests : revue indépendante puis merge automatique

Toute PR ouverte par Claude suit ce cycle, sans attendre de validation manuelle :

1. **Revue indépendante obligatoire.** Avant tout merge, la PR est relue par un relecteur
   qui n'a pas écrit le code : un sous-agent Claude lancé à neuf (sans le contexte de
   l'auteur), qui lit le diff complet et cherche bugs, régressions, problèmes de licence
   et de sécurité. Chaque point bloquant est corrigé (ou réfuté par écrit sur la PR)
   avant le merge. La synthèse de la revue est postée en commentaire sur la PR.
2. **Merge automatique dès que la CI est verte.** Revue passée + CI verte sur le dernier
   commit + aucun conflit : Claude merge la PR lui-même. Si aucun workflow ne tourne sur
   la PR, la revue passée suffit.
3. Une CI rouge se corrige dans la PR ; on ne désactive jamais un test pour passer.

## Connaissances durables

- Ce dépôt fait foi pour le pipeline (`README.md`), le format `anatomo-models/1` (`docs/FORMAT.md`), les noms anatomiques et leurs
  doutes (`docs/NOMS.md`) et les sources et licences (`CREDITS.md`). Toute PR qui change l'un de ces sujets met à jour
  le document correspondant dans la même PR ; la revue indépendante vérifie cette cohérence (une doc fausse ou
  manquante est un point bloquant).
- Les décisions produit, l'état des releases embarquées dans l'app et le travail ouvert sont tenus dans le dépôt de
  l'app (`AnatomoOrg/anatomo`, privé : `CLAUDE.md`, `docs/`), selon sa règle « Gestion des connaissances ». Une décision prise
  ici (nouvelle source, exclusion pour licence, limite du maillage) s'y reporte aussi.
- En fin de tâche, indiquer : documentation mise à jour (liens), aucun changement requis, ou mise à jour bloquée (raison).
