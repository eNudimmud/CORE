<div align="center">

<img src="assets/core-glitch-original.png" alt="CORE" width="480" />

**Une identité. Plusieurs corps.**

*Le corps exécute. Le Core identifie.*

[![License](https://img.shields.io/badge/license-Apache--2.0-555555)](LICENSE)
[![Stage](https://img.shields.io/badge/stage-spec--first-555555)](docs/concept.md)
[![Contracts](https://github.com/eNudimmud/CORE/actions/workflows/ci.yml/badge.svg)](https://github.com/eNudimmud/CORE/actions/workflows/ci.yml)

[Architecture](#architecture) · [Sécurité](#sécurité) · [Spécifications](#spécifications) · [Développement](#développement)

</div>

---

## Une persona qui ne dépend pas de son enveloppe

CORE explore une architecture robotique dans laquelle l'identité d'un agent ne disparaît pas lorsque son corps change.

Une tête de quelques centimètres, dotée d'un visage numérique, de capteurs et d'une interface de dockage, porte l'identité, l'affect, la voix, les routines et la mémoire d'une persona. Elle peut rejoindre un porte-clés, un compagnon mobile ou un humanoïde de deux mètres, sans présumer des capacités de son nouveau corps.

Le raisonnement appartient à une pile agentique externe, telle que Hermes de Nous Research. Le mouvement appartient au corps. CORE constitue la frontière entre ces deux mondes : identité, contexte, autorisation et continuité.

**La persona est portable. L'autorité d'exécution ne l'est jamais implicitement.**

## Architecture

```mermaid
flowchart TD
    A["CERVEAU — Hermes / agent externe"] <-->|Plans et contexte asynchrones| B
    subgraph B["CORE — tête"]
      I["Identité · mémoire · routines"]
      D["Drives · affect · voix"]
      S["Politique locale · sécurité"]
      I --> S
      D --> S
    end
    B <-->|Dock · manifeste · lease| C
    subgraph C["CORPS — compute autonome"]
      R["Réflexes locaux"]
      M["Asservissements et actionneurs"]
      R --> M
      E["Watchdog · arrêt physique"] --> R
    end
```

| Couche | Responsabilité | Interdit |
|---|---|---|
| Tête | Persona, perception, affect, autorisations | Asservissement |
| Cerveau | Raisonnement, planification, plugins | Réflexes critiques |
| Corps | Exécution, limites physiques, état sûr | Autorité implicite |
| Dock | Découverte, négociation, handover | Activation sans manifeste |

### Trois échelles, un contrat

| Porte-clés | Compagnon mobile | Humanoïde |
|:---:|:---:|:---:|
| Présence et interaction | Mobilité et perception | Interaction physique complexe |
| Aucun mouvement présumé | Capacités négociées | Réflexes et limites autonomes |

Ces exemples illustrent les classes de corps ; ils ne constituent pas des produits existants ni des configurations imposées.

### Le temps est un contrat

| Bande | Latence | Dépendance |
|---|---:|---|
| Réflexe | < 20 ms | Locale uniquement |
| Comportement | < 100 ms | Locale uniquement |
| Agentique | > 500 ms | Asynchrone, jamais critique |

Les drives — énergie, humeur, fatigue, curiosité et intégrité — modulent la sélection des buts comme variables homeostatiques bornées. Ils ne remplacent jamais les contrôles de sécurité.

La voix suit la même philosophie : premier son embarqué, fonctionnement hors ligne, puis amélioration facultative par un service cloud de type Dessa.

### Hermes : liberté de calcul

Hermes de Nous Research est le moteur agentique de référence choisi pour CORE : accès aux modèles cloud ou locaux, orchestration auto-hébergeable et outils MCP. Le choix du fournisseur ne doit pas déterminer la propriété de la persona. Le cloud est facultatif ; le mode local dépend des ressources disponibles et ne garantit pas toutes les fonctions hors ligne. Les réflexes et autorisations restent locaux dans tous les modes.

### Recherche et inspirations

- [Rabbit R1 / OS3 — étude initiale](docs/research/rabbit.md) et [analyse approfondie](docs/research/rabbit-r1-deep-dive.md) : interaction physique, personnalisation, énergie et cycle de vie.
- [Puck / Grok Pod — étude comparative](docs/research/puck-grok-pod.md) : terminal vocal ESP32, relais Hermes, personnalisation et limites de portabilité.
- [Nous Research](https://nousresearch.com/) : intelligence agentique et liberté de calcul.
- [Unitree](https://www.unitree.com/) : incarnation robotique, référence externe sans partenariat établi.

Le matériel évolue. Les modèles évoluent. Les corps évoluent. La persona demeure.

## Sécurité

| État | Accès |
|---|---|
| `sealed` | État initial ; mémoire privée inaccessible |
| `degraded` | Fonctions publiques locales et bornées |
| `nominative` | Session authentifiée et droits explicitement accordés |

Le déverrouillage exige une preuve cryptographique du téléphone appairé et une condition de proximité. Les heuristiques sensorielles ne remplacent jamais cette preuve. La récupération physique hors ligne reste obligatoire.

La mémoire profonde est chiffrée et non résidente avant déverrouillage. Les secrets restent hors du dépôt. Un corps inconnu ne reçoit aucune autorisation physique par défaut. Le watchdog et l'arrêt d'urgence doivent fonctionner indépendamment du réseau.

Voir le [modèle de menace](docs/threat-model.md) avant toute décision d'implémentation.

## Spécifications

La documentation précède le code et constitue la référence normative.

| Document | Objet |
|---|---|
| [Concept](docs/concept.md) | Contrats fondateurs |
| [Cycle de persona](docs/persona-lifecycle.md) | États, migration et restauration |
| [Protocole de dockage](docs/docking-protocol.md) | Négociation et handover |
| [Manifeste de capacités](docs/capability-manifest.md) | Compatibilité des corps |
| [Modèle de sécurité](docs/security-model.md) | Identité, secrets et récupération |
| [Bandes de latence](docs/latency-bands.md) | Frontières temporelles |
| [Modèle de menace](docs/threat-model.md) | Surfaces et risques résiduels |
| [Questions ouvertes](docs/open-questions.md) | Arbitrages et défauts provisoires |
| [Glossaire](docs/glossary.md) | Vocabulaire commun |

[Décisions architecturales (ADR)](adr/) · [Schémas JSON v1](spec/v1/)

## Développement

```text
docs/          Contrats normatifs
adr/           Décisions et compromis
spec/          Enveloppes machine-lisibles
firmware/      Tête, corps de référence, réflexes isolés
core-agent/    Documentation du pont agentique
core_agent/    Interfaces Python et drives
docking/       Découverte et négociation
security/      Identité et récupération
voice/         Interfaces vocales
sim/           Fixtures des trois classes de corps
ci/            Tests de contrat
```

### Vérification locale

Prérequis : Python 3.12 et compilateur C99.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
python -m unittest discover -s ci
cc -std=c99 -Wall -Wextra -Werror firmware/head/main.c firmware/head/reflex/reflex.c -o /tmp/core-head
cc -std=c99 -Wall -Wextra -Werror firmware/body-reference/main.c firmware/body-reference/reflex/reflex.c -o /tmp/core-body
```

### État du projet

- [x] Première base documentaire, ADR et schémas
- [x] Squelettes fail-closed et fixtures de contrat
- [x] Workflow CI initial et issues d'arbitrage
- [ ] CI verte et revue exhaustive des contrats
- [ ] Authentification, leases et transitions effectives
- [ ] Qualification matérielle des réflexes et de la sécurité
- [ ] Intégration agentique et vocale

**CORE est actuellement une architecture en développement, pas un robot opérationnel.** Les stubs refusent les opérations non implémentées ; les tests numériques ne démontrent pas les performances temps réel physiques.

Les arbitrages sont suivis dans les [issues](https://github.com/eNudimmud/CORE/issues), selon l'ordre du modèle de menace.

---

<div align="center">

**CORE / eNudimmud**

[Apache-2.0](LICENSE) · [Contribution](CONTRIBUTING.md) · [Sécurité](SECURITY.md)

*Une continuité d'identité, sans continuité implicite de privilèges.*

</div>
