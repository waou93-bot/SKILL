---
name: seo-post-deploy
description: Prendre en charge après déploiement la découverte et l'indexation du site courant, sa liaison GA4–Search Console autorisée, et l'optimisation de visibilité fondée sur données réelles Google, Bing et IA. Conserver les preuves et reprendre les actions inachevées sans promettre classement ni élargir les autorisations.
---

# Référencement après déploiement

Audit en lecture seule par défaut. Déploiement, envoi d’URL, association de comptes et planification sont des actions distinctes. Vérifier la portée et l’état de chacune avant écriture. Un refus confirmé arrête les répétitions identiques.


Exécuter les démarches utiles pour le site de production courant, avec les accès disponibles et dans le périmètre demandé par l'utilisateur. Une demande opérationnelle peut autoriser les soumissions officielles gratuites et les configurations de propriété strictement nécessaires sur ce site ; le skill ne crée pas d'autorisation supplémentaire. Un audit ou une validation du skill reste en lecture seule sur les services externes. Ne pas promettre l'indexation, le classement ou une citation IA.

## Identifier le site et reprendre l'existant

Lire les instructions du projet, son domaine de production, ses décisions SEO et IA, les déploiements et le registre des démarches. Réutiliser les skills seo et ai-seo lorsqu'ils sont disponibles, sans déclencher une nouvelle stratégie complète. Ne jamais réutiliser implicitement le domaine, les comptes ou les résultats d'un autre site. Si plusieurs domaines restent plausibles, demander lequel traiter.

Identifier domaine canonique, langues, pays, pages prioritaires, CMS/hébergement, DNS, comptes Google Search Console et Bing Webmaster Tools, accès API et navigateur. Distinguer connecté, autorisé, vérifié et inaccessible. Ne pas demander des mots de passe ni inscrire de secrets dans les rapports. Un compte connecté ne prouve pas la propriété du domaine ciblé.

Lire [les opérateurs et sources](references/operators.md) pour sélectionner les démarches. Vérifier leurs procédures dans la documentation officielle actuelle avant de les appliquer. Couvrir les services pertinents pour le public et l'activité ; « tous les opérateurs » signifie inventorier les possibilités et justifier les exclusions, pas soumettre partout sans discernement.

## Vérifier la production avant soumission

Contrôler HTTPS, redirections et hôte final, réponses HTTP, robots.txt, meta robots et X-Robots-Tag, canonical, contenu HTML accessible, maillage et sitemaps. Tester accueil et pages prioritaires, puis un échantillon par gabarit/langue ; déclarer la couverture réelle. Examiner CDN/WAF et logs si disponibles. Une simulation d'user-agent ne prouve pas l'accès du robot réel.

Sitemaps : format valide, URLs absolues canoniques, indexables et publiques, index/enfants accessibles, dates lastmod exactes, limites officielles respectées. Exclure preview, administration, données privées, paramètres inutiles et pages non destinées à la recherche. Ne pas indexer une page volontairement privée ou noindex. Les notifications de suppression IndexNow suivent une voie distincte et peuvent concerner des URLs supprimées.

robots.txt gère le crawl et ne protège pas des données privées ; une URL bloquée peut encore apparaître dans Google. Un noindex doit être accessible au robot pour être lu. Ne pas ouvrir une page privée pour rendre son noindex lisible : conserver son contrôle d'accès. Valider le format existant du sitemap plutôt qu'imposer XML : Google accepte aussi les formats texte, RSS et Atom documentés.

Corriger les blocages démontrés dans le périmètre autorisé, avec la stack existante et un diff vérifiable. Ne pas refaire le design. Une correction locale n'est pas une correction en production : respecter les droits de déploiement et vérifier l'état public après publication. Si un blocage touche un sous-ensemble, poursuivre les démarches des pages éligibles et signaler les exclusions.


Pour les soumissions et contrôles par moteur, sélectionner seulement les services concernés et leurs autorisations. Consulter [la procédure détaillée](references/demarches-moteurs.md) avant cette étape.


Pour les outils de mesure ou une optimisation postérieure, distinguer données accessibles et hypothèses. Consulter [la procédure détaillée](references/mesure-apres-livraison.md) avant cette étape.

## Tenir le registre et reprendre

Réutiliser le dossier SEO ; sinon créer SEO/POST_DEPLOY/. Conserver un registre lisible, éventuellement JSON, par domaine et opérateur : propriété, sitemap/URLs, action, date, preuve non sensible, statut, erreur, accès manquant et prochaine action. Statuts utiles : A_FAIRE, FAIT_VERIFIE, SOUMIS_EN_ATTENTE, BLOQUE_ACCES, BLOQUE_TECHNIQUE, NON_APPLICABLE, NON_VERIFIE. Séparer soumission acceptée, sitemap lu, URL indexée, impressions/clics et visibilité IA.

À chaque relance, lire le registre et l'état réel : ne pas recréer une propriété ni soumettre les mêmes URLs inchangées. Reprendre les opérations inachevées ou justifiées par les changements. Avant de réessayer une écriture dont le résultat est inconnu, vérifier si elle a abouti. Respecter quotas et Retry-After ; après deux échecs comparables sans nouveau diagnostic, consigner le blocage et poursuivre ailleurs. Ne pas lancer des scans coûteux ou répétés pour remplir un rapport.

Si une écriture expire sans réponse et qu'aucun statut fiable ne permet de conclure, conserver NON_VERIFIE avec action/lot/date et résultat inconnu ; suspendre sa répétition automatique. L'absence de preuve d'indexation ne prouve pas l'échec de la soumission. Une recherche site: est un indice de visibilité ponctuel, pas un inventaire exhaustif ni une preuve d'absence de l'index.

Proposer des contrôles à J+3, J+7 et J+30 adaptés au projet : lecture des sitemaps, couverture, erreurs, pages prioritaires et premières données de recherche. Une proposition n'est pas une automation créée. Programmer un suivi uniquement sur demande explicite, avec l'outil officiel et notification seulement en cas de changement utile ou intervention nécessaire.

Livrer un bilan concis : site exact, opérateurs couverts/exclus et raisons, démarches exécutées et preuves, corrections publiées ou locales, pages soumises/indexées observées, limites et interventions restantes. Ne déclarer complet que le périmètre effectivement exécuté ; une indexation future reste en attente.

## Scénarios de vérification du skill

Pour les fixtures et le déroulé manuel, lire [les scénarios](references/scenarios.md). Ils vérifient la cohérence des décisions ; ils ne prouvent ni l'exécution par un agent indépendant ni le fonctionnement d'une intégration réelle.

- Nouveau site sans comptes : audit public et préparation possibles ; soumissions authentifiées bloquées explicitement, aucune réussite inventée.
- Site déjà présent dans Google/Bing : réutiliser les propriétés et sitemaps ; traiter les nouveaux changements sans doublons.
- Blog ordinaire : sitemap/Search Console ; aucune utilisation abusive de Google Indexing API.
- Preview noindex et production publique : traiter seulement la production ; préserver la preview.
- IndexNow accepte une notification mais aucune preuve d'indexation : statut de soumission uniquement.
- Site local non éligible ou marché hors cible : exclure les fiches/modules concernés avec raison.
