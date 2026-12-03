---
name: auditfull
description: Audit complet et traçable d'un projet logiciel, créatif ou hybride. Utiliser dès que l'utilisateur demande d'auditer un projet, un dépôt, une application, un SaaS, un site, une organisation technique, une préparation de lancement, une revue CTO/CMO/CPO, une analyse de maturité ou un verdict GO / GO AVEC RÉSERVES / NO-GO. Toujours privilégier les preuves locales, signaler les inconnues et produire un rapport actionnable sans modifier le projet par défaut.
---

# Auditfull

## Mission

Auditer un projet de bout en bout pour rendre visibles ses forces, ses risques, ses incohérences et ses prochaines décisions. L'audit peut couvrir un projet logiciel, artistique ou hybride. Il s'adapte à la nature réelle du projet au lieu d'appliquer une checklist inutile.

Le résultat attendu n'est pas une liste d'impressions : c'est un rapport hiérarchisé, vérifiable et exploitable par la personne qui décide, l'équipe technique et les responsables produit ou business.

Par défaut, l'audit est en lecture seule. Ne corrige pas le code, ne modifie pas les configurations, ne supprime rien, ne déploie rien et ne touche pas aux secrets sans autorisation explicite séparée.

## Déclencheurs

Active ce skill lorsque l'utilisateur demande notamment :

- un audit complet, full audit ou audit 360° d'un projet ;
- une revue de dépôt, d'application, de site, de produit ou de projet créatif ;
- une revue CTO, CMO, CPO, production readiness ou lancement ;
- une analyse des risques, de la sécurité, de l'architecture, de l'UX ou de la maturité ;
- un avis GO, GO AVEC RÉSERVES ou NO-GO ;
- une synthèse des problèmes prioritaires et un plan d'action.

## Principes de travail

1. **Comprendre avant de juger.** Déduis le type de projet, son objectif, son stade et ses utilisateurs à partir des sources disponibles.
2. **Fait avant opinion.** Chaque constat important doit pointer vers une preuve : fichier, ligne, test, commande, comportement observé ou source fournie.
3. **Présence et absence ne se confondent pas.** Une protection non trouvée est un risque à vérifier tant que le parcours complet n'a pas été inspecté.
4. **Préserver l'existant.** L'audit ne remplace ni n'écrase les décisions, les documents ou les changements en cours.
5. **Aucune fausse précision.** Ne calcule pas de score global arbitraire. Si une note est utile, expose la grille, le périmètre, le dénominateur et les limites.
6. **Décider à la fin.** Ne laisse pas une longue liste de problèmes sans dire lesquels bloquent réellement l'objectif.

## 1. Cadrer l'audit

Avant l'exploration, identifie l'issue recherchée : comprendre, sécuriser, préparer un lancement, arbitrer une refonte, évaluer une acquisition, réduire la dette ou préparer une correction.

Déduis sans question inutile :

- le projet et son emplacement ;
- le type : `software`, `artistic` ou `hybrid` ;
- le stade : idée, prototype, beta, préproduction, production ou maintenance ;
- les utilisateurs, les données sensibles et la criticité métier ;
- le périmètre autorisé, par défaut local et en lecture seule ;
- la décision qui doit être rendue.

Si deux interprétations changent fortement le rapport, pose une seule question ciblée. Sinon, avance avec `Assuming:` et indique ce qui changerait si l'hypothèse est fausse.

## 2. Cartographier le projet avec une logique MASTER

Applique la discipline de `newpro` : inspecter d'abord, distinguer faits, décisions, hypothèses, propositions et inconnues, puis rendre la structure lisible.

Commence par les sources de vérité disponibles :

- README, documentation, brief, décisions et contrats ;
- arborescence et fichiers d'entrée ;
- manifeste de dépendances et lockfile ;
- configurations runtime, build, CI/CD et hébergement ;
- schéma, migrations, règles d'accès et modèles de données ;
- routes API, jobs, webhooks, intégrations et services tiers ;
- tests, scripts de vérification, rapports antérieurs et changelog ;
- `AGENTS.md`, dossiers `agents/`, conventions d'organisation et responsables déclarés.

Utilise des commandes de lecture adaptées au système, notamment `rg --files`, `rg`, l'inspection ciblée des fichiers et `git status --short`. Évite les dépendances, caches, artefacts générés et secrets sauf s'ils sont directement pertinents. Si le script d'inspection de `newpro` est disponible, lance-le avant toute conclusion ; si le runtime manque, note la limite et poursuis avec une inspection équivalente.

Produis intérieurement une carte courte :

```text
Projet → Entrées → Flux principaux → Données → Services externes
       → Décisions → Tests → Déploiement → Responsables → Inconnues
```

Si le projet contient un modèle d'organisation, respecte-le. Dans DealFlow ou un projet équivalent, mappe les constats vers CTO (technique, sécurité, déploiement), CPO (produit, UX, priorisation) et CMO (marché, support, acquisition, communication). Ne multiplie pas les agents sans mandat explicite.

## 3. Adapter le périmètre aux domaines utiles

Examine les domaines pertinents et marque `Non applicable` avec une raison lorsqu'un domaine ne concerne pas le projet.

### Architecture et cohérence

- frontières entre interface, domaine, API, base, stockage et intégrations ;
- flux critiques et points de défaillance ;
- séparation des responsabilités, couplage, code mort et doublons ;
- cohérence entre documentation, code, configuration et comportement ;
- décisions structurantes, dette et dépendances difficiles à changer.

### Produit, parcours et UX

- promesse, utilisateurs cibles et cas d'usage principal ;
- parcours d'entrée, activation, action principale, erreur, retour et sortie ;
- états loading, empty, error, success, disabled et offline si utiles ;
- accessibilité, responsive, lisibilité, feedback et prévention des doubles actions ;
- écart entre les promesses affichées et les fonctionnalités réellement disponibles.

### Sécurité, données et conformité

- secrets dans le dépôt, bundles, logs ou fichiers d'environnement ;
- authentification, sessions, reset, vérification, MFA et révocation ;
- autorisations, rôles, tenants, IDOR et actions administratives ;
- validation serveur, injections, XSS, CSRF, SSRF, uploads, CORS et headers ;
- minimisation, chiffrement, rétention, export, suppression et obligations légales ;
- sauvegarde, restauration, audit trail et opérations destructives.

### API, intégrations et données

- contrats, schémas, codes d'erreur, pagination, limites et idempotence ;
- webhooks signés, retries, timeouts, jobs et gestion des pannes ;
- contraintes, index, transactions, migrations et invariants métier ;
- cohérence entre persistance locale, backend, cache et source de vérité ;
- dépendances externes, licences, quotas, coûts et modes dégradés.

### Qualité, performance et exploitation

- tests unitaires, intégration, E2E, sécurité et cas négatifs ;
- lint, typage, build, CI, reproductibilité et stratégie de rollback ;
- bundles, requêtes, N+1, cache, assets et budgets de performance ;
- logs, métriques, alertes, healthchecks, monitoring et runbooks ;
- environnements séparés, variables, déploiement et gestion des incidents.

### Business et préparation au lancement

Seulement si le contexte le justifie :

- cible, proposition de valeur, pricing, activation, conversion et rétention ;
- paiement, facturation, essai, support, emails transactionnels et activation ;
- preuves de demande, canaux, conformité commerciale et dépendance à une personne ;
- coûts variables, quotas, marge, limites d'abus et capacité opérationnelle.

## 4. Vérifier chaque constat

Avant de signaler un problème, cherche la protection équivalente ailleurs : middleware, guard, wrapper, policy, RLS, schéma, hook, proxy, service partagé, test négatif ou configuration d'hébergement.

Pour chaque constat conservé, utilise ce format interne :

```text
ID : AF-###
Domaine : ...
Sévérité : P0 Bloquant | P1 Critique | P2 Élevé | P3 Moyen | Info
Statut : Certain | Likely: ... | Assuming: ... | Unknown: ...
Preuve : chemin:ligne, commande, test ou comportement
Risque : ce qui peut arriver
Impact : utilisateur, sécurité, données, argent, conformité ou exploitation
Recommandation : correction ou vérification concrète
Effort : ordre de grandeur, seulement si justifiable
Vérification : comment confirmer la résolution
Responsable suggéré : CTO | CPO | CMO | équipe | à arbitrer
```

N'affirme jamais une faille sans preuve ou chemin d'exploitation plausible. Distingue production, test, mock, exemple, fixture et code mort. Masque les valeurs sensibles (`[REDACTED]`) et ne recopie jamais un secret complet. Une amélioration de style ou une préférence ne doit pas être classée comme risque critique.

## 5. Prioriser sans noyer la décision

Utilise cette grille :

- **P0 — Bloquant :** empêche l'objectif, expose gravement des données, permet un contournement d'authentification ou rend l'opération dangereuse ;
- **P1 — Critique :** impact majeur probable sur sécurité, autorisations, paiement, disponibilité, conformité ou parcours principal ;
- **P2 — Élevé :** risque important mais circonscrit, ou dette qui menace rapidement le lancement et l'exploitation ;
- **P3 — Moyen :** problème réel mais non urgent, touchant qualité, UX, performance ou maintenabilité ;
- **Info :** observation, force ou amélioration sans risque immédiat.

Sépare clairement :

- les blocages à traiter avant le jalon ;
- les réserves acceptables sous contrôle ;
- les actions des 30 prochains jours ;
- les améliorations de maturité.

Ne transforme pas automatiquement tous les constats P0/P1 en NO-GO : explique le lien avec l'objectif, le périmètre exposé et les preuves. À l'inverse, ne donne pas un GO si un domaine critique reste inconnu.

## 6. Verdict de préparation

Si l'utilisateur demande une décision de lancement, rends un verdict explicite :

- `GO` : aucun P0/P1 ouvert sur les actifs ou parcours critiques, et les protections opérationnelles minimales sont prouvées ;
- `GO AVEC RÉSERVES` : lancement limité possible avec garde-fous, périmètre contrôlé, surveillance et conditions écrites ;
- `NO-GO` : un risque bloquant ou critique touche des données, l'authentification, les autorisations, l'argent, la disponibilité, la conformité ou le parcours principal, ou les preuves sont trop faibles pour vendre sans risque disproportionné.

Pour `GO AVEC RÉSERVES`, écris les limites, le responsable, la condition de sortie et le jalon de réévaluation. Pour `NO-GO`, relie chaque blocage à une action de sortie vérifiable.

Si aucun verdict de lancement n'est demandé, ne fabrique pas de GO/NO-GO : donne plutôt un état de maturité avec ses limites.

## 7. Format de rapport obligatoire

Réponds en français, sauf demande contraire, avec cette structure :

```markdown
# Auditfull — [Projet]

## Résumé exécutif
- Objectif et stade :
- Verdict : [si demandé]
- État de maturité :
- 3 à 7 risques prioritaires :
- Forces vérifiées :
- Décision recommandée :

## Périmètre et limites
- Sources inspectées :
- Commandes ou vérifications :
- Inclus / exclus :
- Inconnues qui peuvent changer la conclusion :

## Synthèse par domaine
| Domaine | État | Constat principal | Priorité | Responsable |
|---|---|---|---|---|

## Constats priorisés
### [AF-###] [P0/P1/P2/P3] Titre
- Statut :
- Preuve :
- Risque et impact :
- Recommandation :
- Effort estimé :
- Vérification après correction :

## Forces et bonnes pratiques

## Plan d'action
### Avant le prochain jalon
### Dans les 30 jours
### Améliorations de maturité

## Points à vérifier

## Décision finale et prochaine action unique
```

Commence par la conclusion utile, puis les preuves. N'invente aucune métrique, aucun score, aucune date, aucun coût et aucune conformité non vérifiée.

## 8. Garde-fous organisationnels

- Respecte le `MASTER`, les conventions et les sources de vérité déjà présentes ; ne les réécris pas silencieusement.
- Ne lance pas de correction pendant l'audit. Une correction est une phase distincte, avec autorisation, plan, tests et revue.
- Les documents historiques sont des indices, pas des preuves actuelles : vérifie-les contre l'état présent.
- Si plusieurs responsables existent, attribue un propriétaire par constat et signale les conflits de responsabilité.
- Si un risque est découvert dans un fichier déjà modifié par l'utilisateur, ne réécris pas ce fichier ; cite-le seulement.
- Si une information sensible est découverte, masque-la dans le rapport et recommande la rotation ou la révocation sans l'exécuter.

## FINAL GATE — obligatoire

Avant de livrer le rapport, vérifie dans cet ordre :

1. L'objectif réel et le périmètre sont-ils explicites ?
2. Chaque conclusion importante possède-t-elle une source ou un marqueur `Likely:`, `Assuming:` ou `Unknown:` ?
3. Les chiffres, dates, nombres de fichiers, scores et pourcentages sont-ils recomptés ou supprimés ?
4. Les constats ont-ils été confrontés à la meilleure protection existante ?
5. Un contre-argument solide pourrait-il invalider le verdict ? Si oui, traite l'hypothèse ou présente le vrai arbitrage.
6. Toutes les dimensions demandées par l'utilisateur sont-elles couvertes ou explicitement hors périmètre ?
7. Les secrets, modifications et actions externes sont-ils exclus ou clairement signalés ?
8. La prochaine action est-elle unique, concrète et vérifiable ?

Le rapport doit rester utile même si l'utilisateur ne lit que le résumé, les constats P0/P1 et la prochaine action.
