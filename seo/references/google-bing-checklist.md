# Checklist Google et Bing

Cette référence est le point unique pour les contrôles de lancement, d'indexation et de comparaison Google/Bing. L'appliquer au périmètre réellement vérifiable : site, environnement, URL, outils et droits disponibles. Elle complète le parcours de déploiement de `production-indexation.md` sans recopier son déroulé.

Sources officielles consultées le 23 octobre 2026. Revalider une règle ou une fonctionnalité qui peut évoluer avant de l'appliquer. Une recommandation, une soumission ou un test favorable ne garantit ni crawl, ni indexation, ni classement, ni citation.

## Registre des contrôles

Pour chaque contrôle applicable, consigner une ligne avec ce format. `PASS` et `FAIL` exigent une preuve datée ; choisir `UNKNOWN` quand l'accès ou les données manquent, et `NA` seulement avec une raison. Déclarer le périmètre, l'échantillonnage, la période et la dernière mise à jour du rapport.

| Contrôle | Moteur/surface | PASS/FAIL/UNKNOWN/NA | URL ou échantillon | Preuve datée | Action |
|---|---|---|---|---|---|
| Distinguer URL publiées, soumises, découvertes, explorées et canoniques indexées | Google et Bing | UNKNOWN | À renseigner | Date, rapport et propriété | À renseigner |
| Séparer impressions, clics, citations IA et conversions ; donnée absente = inconnue, jamais zéro | Recherche, réponses IA, analytics/CRM | UNKNOWN | À renseigner | Date, période, source et limites | À renseigner |
| Vérifier la propriété, l'inspection d'URL et l'état rapporté par chaque moteur | Google Search Console et Bing Webmaster Tools | UNKNOWN | À renseigner | Date et capture/export | À renseigner |
| Ne pas employer le compteur `site:` comme inventaire exhaustif ni preuve de couverture complète | Google et autres moteurs | UNKNOWN | À renseigner | Requête et date | À renseigner |
| Noter les limites d'échantillonnage, les fenêtres et les délais de rapport | Google, Bing et mesure | UNKNOWN | À renseigner | Rapport et date de fraîcheur | À renseigner |
| Vérifier le domaine et la portée exacte des propriétés | Google Search Console et Bing Webmaster Tools | UNKNOWN | À renseigner | Propriété et méthode de vérification | À renseigner |
| Limiter le sitemap aux URL canoniques, indexables et fonctionnelles ; `lastmod` reflète une modification réelle | Google et Bing | UNKNOWN | À renseigner | Sitemap, HTTP, canonical et date | À renseigner |
| Contrôler statuts HTTP, destination et chaîne de redirections ; 301/308 permanentes, 302/307 temporaires | Google, Bing et utilisateurs | UNKNOWN | À renseigner | URL de départ, chaîne, destination et date | À renseigner |
| Vérifier canonical déclarée/choisie, doublons et variantes d'URL | Google et Bing | UNKNOWN | À renseigner | Inspection moteur et échantillon | À renseigner |
| Contrôler `robots.txt`, meta robots, `X-Robots-Tag` et restrictions CDN/WAF | Googlebot et Bingbot | UNKNOWN | À renseigner | Réponse HTTP, rendu et règles accessibles | À renseigner |
| Vérifier que le contenu et les liens essentiels sont accessibles sans interaction ; inspecter le rendu réel | Google et Bing | UNKNOWN | À renseigner | HTML initial, rendu et URL | À renseigner |
| Contrôler le maillage, les pages orphelines, la profondeur, mobile, performance et langues | Site et moteurs | UNKNOWN | À renseigner | Crawl, appareils, pages et date | À renseigner |
| Vérifier la documentation actuelle, la clé, les moteurs participants et les limites avant IndexNow | IndexNow | UNKNOWN | À renseigner | Documentation, endpoint et date | À renseigner |
| Notifier uniquement les créations, modifications et suppressions réelles | IndexNow | UNKNOWN | À renseigner | Diff de contenu ou état de suppression | À renseigner |
| Contrôler les réponses et erreurs, respecter les limites et éviter les renvois en boucle d'URL inchangées | IndexNow | UNKNOWN | À renseigner | Journal HTTP, clé masquée et date | À renseigner |
| Séparer notification acceptée et indexation observée ; réserver l'Indexing API Google aux types officiellement éligibles | IndexNow et Google Indexing API | UNKNOWN | À renseigner | Réponse puis inspection moteur | À renseigner |
| Rédiger des titles, H1, URL et descriptions clairs, naturels et adaptés à l'intention | Pages prioritaires | UNKNOWN | À renseigner | Page et requête visées | À renseigner |
| Préserver les URL et titres performants sauf motif mesuré ; privilégier la valeur originale et vérifiable sans quota artificiel de longueur | Pages prioritaires | UNKNOWN | À renseigner | Historique, métriques et contenu | À renseigner |
| Ajouter uniquement des données structurées pertinentes, conformes au contenu visible ; schema, FAQ ou fraîcheur ne garantissent pas classement ou citation | Google et surfaces compatibles | UNKNOWN | À renseigner | Contenu visible et validation | À renseigner |
| Traiter les affirmations algorithmiques listées ci-dessous comme hypothèses, pas comme règles acquises | Google, Bing et Copilot | UNKNOWN | Pages testées et témoins | Sources, observation et date | À renseigner |
| Comparer périodes, pays, appareils et groupes de pages comparables ; séparer citations, fidélité, visites et résultats commerciaux | Google, Bing et rapports IA | UNKNOWN | Panel et fenêtre | Exports et date | À renseigner |
| Consulter AI Performance et Topics Portfolio seulement si disponibles et alimentés ; qualifier l'incertitude des estimations | Bing Webmaster Tools / Copilot | UNKNOWN | Propriété et fenêtre | Rapport, date et avertissements | À renseigner |
| Documenter chaque expérience et son retour arrière avant toute modification | Site et moteurs/surfaces concernés | UNKNOWN | Pages traitées et témoins | Hypothèse, date, métrique, durée | À renseigner |

## 1. Preuves et mesures

- Garder des états distincts : URL publiée, soumise, découverte, explorée, canonique sélectionnée et indexée. Ajouter les impressions, clics, citations IA et conversions comme mesures différentes ; ne pas déduire l'une de l'autre.
- Pour les vérifications Google et Bing, utiliser Search Console, Bing Webmaster Tools et l'inspection d'URL. L'inspection Google des données d'index et le test en direct répondent à des questions différentes ; Bing expose aussi son état d'index et une vue URL en direct. Consigner la date de chaque observation.
- Une requête `site:` peut aider à examiner des résultats, mais son nombre n'est pas un inventaire exact. Google précise que les URL retournées ne sont pas toujours exhaustives.
- Une métrique ou un rapport inaccessible, non encore alimenté ou absent est `UNKNOWN`, jamais `0`. Noter la période, le fuseau si pertinent, la date de fraîcheur, les limites d'export et l'échantillonnage. Un échantillon ne devient pas un audit exhaustif par extrapolation.

## 2. Découverte et technique

- Vérifier que les propriétés Google et Bing couvrent le bon domaine, protocole, hôte et sous-domaines. Ne pas confondre compte connecté et propriété vérifiée.
- Soumettre des sitemaps lisibles contenant uniquement des URL canoniques, indexables, accessibles et fonctionnelles. N'actualiser `lastmod` qu'en cas de modification significative ; une soumission est un signal de découverte, pas une garantie d'exploration ou d'indexation.
- Contrôler statuts HTTP et chaînes de redirections, destination, canonicals, doublons, `robots.txt`, meta robots, en-tête `X-Robots-Tag` et règles CDN/WAF pertinentes. Employer 301/308 pour un déplacement permanent et 302/307 pour un changement temporaire.
- Vérifier que le contenu essentiel et les liens sont accessibles au robot sans clic, connexion ou interaction utilisateur. Comparer la réponse, le HTML initial et le rendu réel fourni par l'outil disponible.
- Examiner maillage interne, pages orphelines et profondeur selon un crawl déclaré ; vérifier les gabarits mobiles, les performances et les annotations/langues pertinentes. Indiquer les URL non couvertes.

## 3. IndexNow et API

- Avant toute implémentation, consulter la documentation IndexNow et la liste actuelle des moteurs participants. Vérifier l'intégration native du CMS, hébergeur ou CDN avant d'ajouter une seconde intégration.
- Déclencher IndexNow uniquement après création, modification substantielle ou suppression réelle. Vérifier l'hôte, la clé et son fichier public, la réponse et les erreurs ; masquer la clé dans les journaux. Respecter quotas, tailles de lots et délais documentés par le service participant. Ne pas resoumettre les URL inchangées en boucle.
- Distinguer la notification acceptée de l'exploration et de l'indexation effectives, à confirmer dans les outils du moteur concerné.
- Google indique que son Indexing API concerne les pages avec `JobPosting` ou `BroadcastEvent` dans un `VideoObject`. Ne pas l'employer pour des pages ordinaires.

## 4. Contenu

- Rédiger des titles, H1, URL et descriptions explicites, naturels et alignés sur l'intention. Les moteurs peuvent réécrire les titres ou extraits affichés.
- Préserver les URL et titres déjà performants sauf raison étayée par les mesures, une erreur ou un besoin utilisateur. Évaluer les changements selon une fenêtre compatible avec les délais de recrawl.
- Prioriser une valeur originale, utile et vérifiable. Aucun quota de mots ou longueur idéale n'est présumé.
- Employer les données structurées seulement quand elles décrivent fidèlement le contenu visible et respectent la documentation actuelle. Schema, balisage FAQ et dates artificiellement rafraîchies ne garantissent ni meilleur classement ni citation.

## 5. Hypothèses à tester

Ne pas transformer en règles acquises, sans mécanisme documenté et preuve causale adaptée :

- une pondération supérieure de l'exact-match sur Bing ;
- un avantage de classement lié à l'âge du domaine ;
- un bonus automatique pour les liens `.edu` ou `.gov` ;
- un effet direct des likes et partages sociaux ;
- une longueur idéale universelle de contenu ;
- l'obligation d'être dans le top 10 Bing pour être cité par Copilot.

Distinguer une corrélation observée, un mécanisme décrit par une source officielle et une causalité démontrée. Pour chaque test, noter l'hypothèse, les pages concernées, un groupe témoin si possible, la date, la métrique primaire, la durée d'observation et le plan de retour arrière.

## 6. Comparaison et suivi

- Comparer Google et Bing sur des périodes, pays, appareils et groupes de pages comparables. Ne pas agréger des fenêtres ou surfaces différentes sans les signaler.
- Exploiter les rapports Bing AI Performance et Topics Portfolio seulement lorsqu'ils sont disponibles et alimentés. Topics Portfolio est présenté en bêta ; les sujets peuvent être classés imparfaitement, certains peuvent manquer faute de données suffisantes, et ses nombres sont directionnels ou approximatifs.
- Rapporter séparément citations, exactitude/fidélité des réponses, visites, clics et résultats commerciaux. Une citation ne prouve ni visite, ni exactitude, ni conversion.
- Pour chaque expérience, consigner : hypothèse, pages concernées, témoins si possible, date de début, métrique, durée d'observation et retour arrière.

## Sources officielles

Sources consultées le 23 octobre 2026. Reprendre la documentation à la date de chaque mise en œuvre.

- Bing : [Webmaster Guidelines](https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a), [Webmaster Support](https://www.bing.com/webmasters/help/webmaster-support-24ab5ebf), [URL Inspection](https://www.bing.com/webmasters/help/URL-Inspection-55a30305).
- IndexNow : [FAQ](https://www.indexnow.org/faq), [documentation](https://www.indexnow.org/documentation), [moteurs participants](https://www.indexnow.org/searchengines).
- Google Search Central : [opérateurs de recherche](https://developers.google.com/search/docs/monitor-debug/search-operators), [opérateur `site:`](https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site), [inspection d'URL](https://support.google.com/webmasters/answer/9012289), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [redirections](https://developers.google.com/search/docs/crawling-indexing/301-redirects), [Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart), [fonctionnalités IA](https://developers.google.com/search/docs/appearance/ai-features), [données structurées](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [titres](https://developers.google.com/search/docs/advanced/appearance/good-titles-snippets) et [extraits](https://developers.google.com/search/docs/appearance/snippet).
- Bing Webmaster Blog : [AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) et [Topics Portfolio](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/).
