# Rabbit R1 — étude approfondie
29 décembre 2026. Complément non normatif de [rabbit.md](rabbit.md). Aucun essai physique.
## Matériel
78 × 78 × 13 mm, 115 g, Helio P35 Cortex-A53 octocœur 2,3 GHz, PowerVR GE8320, 4 Go RAM, 128 Go, AOSP 13 à la livraison, TFT tactile 2,88 pouces 60 Hz, caméra rotative 8 MP, double micro, haut-parleur 2 W, batterie 1000 mAh non amovible, Wi-Fi 2,4/5 GHz, Bluetooth 5, LTE nano-SIM. Source : https://www.rabbit.tech/support/article/what-is-rabbit-r1
Démontage : https://www.ifixit.com/Teardown/Rabbit%2BR1%2BTeardown/176654 . Capot collé, batterie fixée au capot, carte vissée, nappes, caméra motorisée. CORE : fixation réversible, accès batterie, remplacement des sous-ensembles. Comparer ESP32-S3, Linux embarqué et SoC Edge AI ; aucun choix arrêté.
## OS3
Rebirth annoncé le 24 décembre 2026, OTA pour appareils existants : https://rabbit.tech/newsroom/r1-rebirth . R1/web/messageries → orchestration cloud → modèles hébergés/BYOK/local, MCP, agents Mac/Windows/Linux. Les conditions https://www.rabbit.tech/terms-of-use précisent le transit des ressources nécessaires par Rabbit et le fournisseur LLM, et excluent les usages critiques ou sans supervision. CORE : orchestration Hermes auto-hébergeable, autorité locale et réflexes indépendants.
## UX et cycle de vie
Push-to-talk, molette, tactile, avatar, voix, journal. Studio : génération de programmes, simulation, correction, installation, partage QR. CORE Studio candidat : manifestes, simulation de corps, tests, approbation, signature et rollback. Check-in proactif déclenché par utilisateur, lecture seule, fallback local (corrige le statut provisoire de la note initiale). Hors ligne : horloge, alarmes, musique, caméra, enregistrements, transfert et certains programmes locaux. Les anciens programmes ne migrent pas directement : prévoir versionnage et migrations reproductibles. Source https://rabbit.tech/support/article/r1-rebirth
## Énergie et économie
Veille annoncée 30–40 h après Rebirth, non mesurée : https://www.theverge.com/ai-artificial-intelligence/1062692/rabbit-r1-rebirth-os3-software-update . Hypothèse 1000 mAh × 3,7 V × 85 % = 3,145 Wh utiles ; à 50/200/600/1200 mW : 62,9/15,7/5,24/2,62 h théoriques. Mesurer veille, écran, audio, radio, caméra et recharge dockée. Prix annoncé 199 USD première année puis 240 USD/an, soit 679 USD sur trois ans hors port, taxes et crédits. BYOK possible ; traitement IA des enregistrements désormais facturé en usage : https://rabbit.tech/support/article/r1-os3-usage .
## Sécurité
Incident de clés API 2024, rotation et absence d'exposition client selon Rabbit : https://www.rabbit.tech/security-investigation-062524 . Coffre de secrets, privilèges minimaux, révocation, chiffrement, OTA signée, restauration, protection contre injection et absence d'autorité physique implicite. Ne pas présumer de vulnérabilité actuelle.
## Validation proposée
| Test | Mesures |
|---|---|
| Voix | latence bouton-feedback, premier son, réponse p50/p95 |
| Énergie | Wh/jour, courant veille/pics, température |
| Hors ligne | couper WAN, capture locale, état sûr, synchronisation consentie |
| Skills | création, sandbox, refus de permissions excessives, rollback |
| Continuité | export/restauration, changement de corps sans héritage de droits |
| Confidentialité | flux, stockage, effacement, révocation |
| Maintenance | remplacement batterie/écran, OTA interrompue |
| Utilité | comparer tâches réelles au smartphone et terminal Hermes |
## Retours indépendants
https://www.wired.com/review/rabbit-r1 ; https://www.androidauthority.com/rabbit-r1-review-3440725/ : critiques historiques sur fiabilité, autonomie et utilité. Ne pas les extrapoler sans essais à Rebirth.
## Conclusion
Benchmark UX et produit, pas modèle de dockage robotique. Seuils à arbitrer via ADR existants. Aucun changement normatif ou de code.

## Synthèse stratégique validée par le porteur du projet

Rabbit est une référence d'interaction et de design industriel ; Nous Research/Hermes une référence d'intelligence agentique ; Unitree une référence d'incarnation robotique. Aucun partenariat n'est établi. CORE n'a pas vocation à reproduire le R1 mais à porter une identité indépendante des modèles et des corps. Hermes est retenu précisément pour le choix cloud/local. La cible distingue trois modes : local auto-hébergé, cloud explicitement autorisé, hybride avec routage contrôlé. Aucun mode ne modifie les permissions physiques. Pas de fallback cloud silencieux. Le mode dégradé sans moteur conserve uniquement les fonctions locales autorisées.

### Comparaison cible
| Axe | Rabbit | CORE |
|---|---|---|
| Interaction et avatar | Terminal personnel | Persona portable |
| Applications générées | Studio | Skills Hermes et studio candidat avec sandbox |
| Calcul | Orchestration distante, modèles externes possibles | Orchestration auto-hébergeable, modèles locaux/cloud |
| Corps | Terminal fixe | Dock universel et capacités négociées |
| Économie | Service commercial | Matériel durable et services facultatifs, hypothèse à étudier |
| Sécurité | Produit agentique | Autorité physique locale, fail-closed |

### Priorités de recherche
1. Mesurer latence et énergie du terminal.
2. Comparer plateformes embarquées et réparabilité.
3. Prototyper le pont Hermes local/cloud avec consentement explicite et test de coupure WAN.
4. Étudier CORE Studio : création de skills, simulation, permissions, signature et rollback.
5. Tester export/restauration de persona et changement de corps sans transfert implicite de droits.
6. Évaluer coûts matériels, calcul, maintenance et services sur plusieurs années.

Les performances et caractéristiques Rabbit rapportées restent à vérifier sur appareil et sources primaires ; aucune validation expérimentale ni sélection matérielle définitive. CORE Studio et le modèle économique restent des pistes, non des engagements de livraison.
