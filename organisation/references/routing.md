# Routage, capacités et escalade

## Choisir selon le travail à accomplir

| Situation | Rôle principal | Passage utile seulement si nécessaire |
| --- | --- | --- |
| Faute, extraction, classement ou formatage | LUNA | Répondre directement ; aucun plan, Business ou délégation de routine. |
| Backlog, priorités, dépendances, critères d'acceptation | TERRA | SOL pour une incertitude de faisabilité déterminante. |
| Bug, code, tests, intégration | SOL | TERRA si le découpage est substantiel ; ASTRA seulement si une décision critique apparaît. |
| Architecture majeure, stratégie, arbitrage très incertain | ASTRA | Expertise spécialisée vérifiée, dont New Pro Brain s'il existe ; SOL pour des preuves techniques. |
| Nouveau produit payant | TERRA pour cadrer | Business avant réalisation importante ; ASTRA pour les arbitrages qui le justifient, SOL ensuite dans le périmètre autorisé. |
| Audit économique d'un produit existant | Business si disponible | Rôle TERRA pour organiser les éléments ; ASTRA si l'arbitrage est critique. Préserver l'historique. |

Ne pas imposer une succession LUNA → TERRA → SOL → ASTRA. Le rôle principal peut suffire. La validation ordinaire reste au niveau adapté à la tâche ; ASTRA n'est pas une étape systématique.

## Vérifier ce que l'hôte permet

1. Lire les outils et capacités de la session. Distinguer disponibilité des sous-agents, choix du modèle et réglage de l'effort : une capacité ne prouve pas les autres.
2. Réévaluer le catalogue exposé à chaque mission pertinente et dès qu’il change. Respecter un choix utilisateur applicable. Filtrer selon les autorisations, les outils requis et les capacités nécessaires au mandat. Privilégier la meilleure qualité démontrée pour cette tâche par les capacités documentées ou des essais comparables. À qualité égale, départager par coût total et délai connus. Ne jamais classer par nom, date ou numéro de version. Ne pas lancer un agent uniquement pour changer de modèle.
3. Ne pas modifier le modèle par défaut ni la configuration globale pour effectuer le routage. `agents/openai.yaml` décrit l'interface et l'invocation du skill ; il ne lance ni ne sélectionne aucun modèle.
4. Si la sélection est impossible ou indécidable, garder le modèle actif. Si un modèle disparaît, réexaminer les candidats admissibles. Vérifier le modèle effectivement utilisé si l’hôte le révèle. Sinon indiquer que le choix est non vérifié lorsque cela affecte le résultat. La possibilité de déléguer reste indépendante du choix du modèle.

## Évaluer la séparabilité avant de déléguer

La difficulté seule ne justifie pas plusieurs agents. Classer la tâche à partir de quatre questions :

1. Les branches peuvent-elles produire des résultats utiles sans attendre les mêmes étapes intermédiaires ?
2. Les agents peuvent-ils travailler avec des entrées stables et des périmètres de fichiers distincts ?
3. Les sorties peuvent-elles être vérifiées séparément puis intégrées par Organisation ?
4. Une branche peut-elle échouer sans invalider silencieusement le travail des autres ?

| Classe | Profil | Décision par défaut |
| --- | --- | --- |
| FAIBLE | Travail séquentiel, état partagé, mêmes fichiers ou décisions fortement couplées. | Un agent ; rôles successifs. |
| MOYENNE | Quelques branches indépendantes, mais une intégration ou décision commune reste nécessaire. | Délégation ciblée d'une branche en lecture seule ou sur fichiers distincts. |
| FORTE | Livrables indépendants, entrées stables, preuves séparables et intégration simple. | Parallélisation autorisée si l'hôte, les permissions et le coût le permettent. |

Si la classe est incertaine, commencer en mono-agent. Ne déléguer qu'après avoir isolé une branche avec un livrable et des critères d'acceptation propres. Une recherche parallèle, une inspection de composants distincts ou des évaluations indépendantes peuvent être séparables ; un correctif traversant le même état ou les mêmes fichiers ne l'est généralement pas.

## Déléguer seulement un travail indépendant

Vérifier d’abord les instructions de session et du projet. Une capacité technique ne donne aucune autorisation. Respecter une demande de travail seul. Une équipe prévue par un spécialiste suit ces mêmes limites. Le pilote coordonne les mandats, sans sous-délégation.

Découper par résultats indépendants. Déléguer si le gain de qualité ou de délai justifie la coordination et le contexte transmis. Utiliser les places libres annoncées ou, si seule la capacité totale est connue, retrancher les places occupées, pilote compris si comptabilisé. Ne jamais soustraire deux fois les mandats actifs. Réexaminer les disponibilités à chaque retour. Sans capacité vérifiable, sans autorisation ou en cas de refus, poursuivre dans le fil sans revendiquer une revue indépendante. Ne jamais remplacer une approbation humaine par une revue automatisée.

Pour chaque mandat préciser résultat, entrées minimales, critères, fichiers attribués, permissions et vérifications. Préserver les travaux des autres intervenants.

Aucune écriture concurrente dans les mêmes fichiers. Préférer une revue en lecture seule ou des propriétaires de fichiers distincts. Organisation reste responsable de l'intégration, de la résolution des divergences et de la vérification de l'ensemble ; ne pas consommer tout l'effort dans la délégation.

Chaque restitution indique : actions réellement faites, fichiers touchés, preuves et commandes exécutées, limites, décisions attendues. Annoncer une revue indépendante ou plusieurs modèles uniquement lorsque cela a réellement eu lieu.

## Diagnostiquer avant d'escalader

Après un échec, examiner le symptôme, les entrées, les preuves, les permissions et la reproductibilité. Distinguer bug local, contexte manquant, capacité indisponible et décision d'architecture. Ne pas augmenter automatiquement modèle, effort, nombre d'agents ou périmètre.

Escalader uniquement quand le diagnostic révèle une incertitude ou une conséquence justifiant le rôle supérieur. Réutiliser les preuves encore valides en précisant ce qu'elles couvrent ; invalider celles que les changements rendent caduques. En cas de blocage d'autorisation, respecter les protections et présenter l'action précise nécessaire.

## Expérimentation, reprise et mesure

Pour les inventaires et revues, limiter l’accès à la lecture quand elle suffit. Distinguer une consigne de lecture seule d’une restriction technique. Préserver la qualité avant d’optimiser les ressources.

Les deux reprises expérimentales maximum concernent la récupération après échec, pas les vérifications normales. Respecter les limites plus strictes. Ne fixer un budget que sur une base connue ou convenue.

Garder une trace proportionnée : objectif, contraintes, versions et sources des faits, périmètre, autorisations, résultats et critères, étapes invalidées, nombre de reprises et décisions. Ne réutiliser un fait que dans sa portée et tant que sa source et ses dépendances restent valides. Une reprise ne modifie pas les règles de gouvernance.

Sur un essai représentatif, relever les valeurs réellement accessibles : temps total, tokens et coût total, nombre d’agents et de reprises, réussite selon critères explicites, échecs et régressions. Marquer chaque donnée indisponible. Une comparaison exige des entrées, critères, environnement et périmètre comparables ; signaler les différences, le nombre d’essais et l’incertitude. Une simulation de scénario ne démontre ni application automatique ni économie réelle.

## Coût de coordination

Avant de déléguer, vérifier si le gain plausible dépasse la lecture initiale, les transmissions et l’intégration. Garder la tâche locale si les branches se bloquent mutuellement. Transmettre uniquement les entrées utiles. En cas de refus confirmé, arrêter la branche et ne jamais multiplier les appels identiques.

Pour une comparaison autorisée, rejouer à entrées égales seul puis avec branches indépendantes. Chronométrer du lancement à la synthèse vérifiée. Cumuler les tokens du pilote et des branches une seule fois, cache ventilé. Signaler les données absentes. Préférer le mode le plus sobre à qualité égale, en respectant les contraintes de délai. Voir le [protocole](comparaison.md).
