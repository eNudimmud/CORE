# ADR 6 — Mémoire chiffrée non résidente et secrets matériels

Statut : accepté (mandat initial).

## Contexte
Voir docs/concept.md et docs/threat-model.md.

## Décision
Mémoire chiffrée non résidente et secrets matériels.

## Alternative écartée
Mémoire toujours accessible : incompatible avec les contrats fondateurs.

## Conséquences
Perte : Latence et simplicité. Les tests de refus sont obligatoires avant activation.
