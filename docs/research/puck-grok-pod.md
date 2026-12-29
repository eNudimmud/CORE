# Puck / Grok Pod — étude comparative CORE
29 décembre 2026 — recherche non normative, sans essai indépendant. Priorité de recherche proposée : P1.

## Sources primaires
- https://meetpuck.app/grok-pod/ — offre et matériel provisoire.
- https://meetpuck.app/integrations/ — routes agentiques et limites.
- https://meetpuck.app/puckos/ — firmware et fonctionnement local.
- https://meetpuck.app/guides/grok-pod-session/ — essais fabricant sur matériel de développement, 4 et 15 novembre 2026.
- Comparaison interne : [Rabbit](rabbit-r1-deep-dive.md).

## Produit et maturité
Terminal vocal de bureau à écran expressif, commercialisé en précommande à 299 USD, expédition estimée au 31 janvier 2027. Ce n'est pas un produit livré et qualifié par CORE. Les essais fabricant distinguent la voix Grok directe et la délégation explicite à un bot configuré ; la reprise du bot personnel existant, de son historique et de ses routines reste non vérifiée sur l'édition commerciale. Hermes est une route annoncée vers un hôte joignable, non une intégration native embarquée démontrée.

## Matériel de référence
| Élément | Donnée annoncée |
|---|---|
| Enveloppe | sphère Ø80 mm, environ 100 g, provisoire |
| Carte de référence | 52 × 52 × 15,5 mm, 39 g |
| Calcul | ESP32-S3R8, Xtensa LX7 double cœur 240 MHz |
| Mémoire | PSRAM 8 Mo, flash 16 Mo |
| Écran | AMOLED rond tactile 1,75 pouces, 466 × 466, CST820B |
| Alimentation | USB-C 5 V, batterie rechargeable 450 mAh |
| Radio | Wi-Fi 2,4 GHz |
| Audio | micro MEMS, ES8311, haut-parleur 1 W |
| Interaction | vibration, deux boutons programmables, bouton alimentation |
| Capteurs | IMU BMI270, RTC RX8130CE |
Caméra, proximité, luminosité, dock universel et stockage sécurisé de persona : non établis par la fiche. Ne pas confondre carte de référence et produit final. ESP32-S3 est un candidat de prototype, pas un choix validé ; comparer Linux embarqué, stockage, caméra, consommation et sécurité.

## Architecture et UX
Pod → liaison Wi-Fi → relais configuré → service vocal ou agent sur hôte → outils autorisés → réponse audio/visuelle. Clés fournisseur côté hôte, credential d'appairage côté dispositif selon le fabricant. MCP, API et webhooks sont des voies côté hôte/relais ; ne pas supposer un client MCP embarqué. Ollama et Hermes peuvent tourner sur un ordinateur externe ; la voix peut encore dépendre du WAN. puckOS propose horloge et minuterie locales, écrans de voix et personnage ; firmware en accès anticipé payant, licence source et reproductibilité non établies. Studio configure l'ordre des écrans ; pont Mac USB puis Wi-Fi annoncé. Ne pas confondre personnalisation visuelle et migration d'identité. Push-to-talk, signal haptique, états d'écoute et retour audio constituent des références UX. Les reçus d'actions doivent provenir du service destinataire, pas d'une affirmation du modèle.

## Énergie et économie
Hypothèse de calcul uniquement : 0,45 Ah × 3,7 V × 0,85 = 1,42 Wh utiles. À 50/200/600/1200 mW moyens : environ 28,3/7,1/2,4/1,2 h. Aucune autonomie mesurée. Prix initial 299 USD hors coûts éventuels de calcul, API, relais, taxes et maintenance. TCO trois ans = achat + 36 × coûts mensuels + maintenance ; aucun tarif récurrent supposé. Vérifier réparabilité, batterie remplaçable, disponibilité pièces, conditions de mise à jour et récupération.

## Comparaison
| Axe | Rabbit R1 | Puck | CORE cible |
|---|---|---|---|
| Interaction | terminal multimodal | voix et visage minimaliste | persona expressive et perception |
| Agent | orchestration Rabbit | relais/hôte configurable | Hermes auto-hébergeable |
| Local | fonctions locales et routes externes | horloge/minuterie, hôte local possible | local/cloud/hybride explicite |
| Identité portable | non établie | non établie | export/restauration chiffrés |
| Corps interchangeable | non documenté | non documenté | dock, manifeste, lease |
| Autorité physique | non documentée | non documentée | fail-closed et réflexes locaux |
| Ouverture | à qualifier par composant | firmware payant, licence à vérifier | Apache-2.0 |

## Sécurité et implications CORE
Conserver la séparation tête/cerveau/corps. Appairage cryptographique, révocation, anti-rejeu, transport authentifié, secrets hors firmware, minimisation audio, indication de capture, consentement explicite aux routes cloud, absence de fallback silencieux. Les réponses agentiques et les outils MCP ne donnent aucun droit moteur. Le dock négocie les capacités et les leases indépendamment. En cas de perte réseau, identité privée scellée selon état et fonctions locales bornées ; réflexes du corps indépendants. CORE Studio reste une piste : configuration versionnée, simulation, permissions, signature et rollback. Aucun partenariat ni compatibilité directe avec Puck supposé.

## Plan de qualification
| Essai | Critère / mesure |
|---|---|
| Voix | bouton-feedback, premier son, p50/p95, erreurs, annulation |
| Hermes | requête connue sur hôte local puis cloud autorisé ; vérifier destination et résultat |
| WAN coupé | hôte LAN disponible puis indisponible ; aucune bascule cloud implicite |
| Énergie | Wh/jour, veille, écran, audio, Wi-Fi, caméra CORE, recharge dockée |
| Identité | export/restauration, révocation, appareil perdu, aucun héritage de droits |
| Sécurité | rejeu, relais non authentifié, injection, action non autorisée, refus |
| Dock | corps inconnu, perte de lease, déconnexion et état sûr |
| Maintenance | OTA interrompue, rollback, accès batterie et écran |
| UX | tâches réelles face au smartphone, accessibilité, confidentialité audio |
| Économie | BOM, coûts API/relais, réparabilité, TCO trois ans |

Seuils d'acceptation à définir via les ADR et contrats existants ; les bandes de latence CORE restent inchangées. Aucun résultat expérimental inventé.

## Conclusion
Puck valide l'intérêt commercial d'une interface physique légère et d'un agent déporté configurable, sans démontrer la continuité de persona ni le dockage universel. CORE doit conserver Hermes comme moteur de référence et son indépendance des corps, des fournisseurs et des permissions physiques. Étudier Puck comme benchmark, non comme dépendance. Prochain jalon proposé : prototype vocal local Hermes et qualification comparative des plateformes avant sélection matérielle.
