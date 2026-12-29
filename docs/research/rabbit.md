# Rabbit — référence de recherche CORE

Source primaire : https://rabbit.tech/ (consultée le 29 décembre 2026).

Statut : étude non normative, sans affiliation ni dépendance imposée. Les fonctionnalités ci-dessous sont déclarées par le fabricant, non testées indépendamment.

## Observations

- R1 Rebirth / OS3 : interaction physique directe, bouton vocal, molette et écran compact ; continuité de l'agent entre terminal, web, Telegram et ordinateurs.
- Création de programmes par langage naturel ; partage QR et personnalisation. Studio de bureau avec écran réel distant, esquisse, édition et essai avant installation.
- Journal multimodal, enregistrement hors ligne puis transcription, traduction, rappels et transfert de fichiers.
- Choix de fournisseur IA via clés API prises en charge ; certaines fonctions restent disponibles hors connexion, mais le raisonnement local souverain n'est pas établi.
- Check-ins contextuels proactifs annoncés comme à venir, en lecture seule.
- Matériel : écran 2,88 pouces, caméra rotative 8 MP, 4 Go RAM, 128 Go stockage, batterie 1000 mAh, Wi-Fi/LTE/Bluetooth, 78 × 78 × 13 mm.

## Pistes CORE à étudier

| Axe | Hypothèse à prototyper |
|---|---|
| Interaction | Bouton physique, feedback immédiat, visage expressif et interaction sans téléphone |
| Skills | Création vocale de routines Hermes, manifeste de permissions, sandbox, validation et rollback |
| Studio | Simulateur de visage et de corps, prévisualisation et déploiement contrôlé |
| Continuité | Persona exportable, journal chiffré et synchronisation explicite |
| Hors ligne | Mesurer autonomie, latence, consommation et comportement dégradé |
| Proactivité | Suggestions contextuelles sans délégation implicite de privilèges |
| Économie | Comparer coût matériel, abonnement, maintenance et exécution locale |

## Différenciation

CORE conserve ses contrats spec-first : identité portable entre corps, dock et manifeste de capacités, autorité physique négociée, réflexes locaux indépendants du réseau, fail-closed, restauration souveraine et pont agentique externe (Hermes). Ne pas confondre choix de fournisseur cloud et autonomie locale. Rabbit est un benchmark UX et produit, pas une spécification de robotique ni une preuve de sécurité.

## Questions ouvertes

Étudier OS3 et ses mécanismes d'exécution, permissions, stockage, export, fonctionnement dégradé, consommation et mises à jour. Vérifier les limites réelles par documentation et essais avant tout ADR. Aucun changement normatif ni choix de composant à ce stade.
