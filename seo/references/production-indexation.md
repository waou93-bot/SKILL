# Contrôles dépôt, publication et indexation

Appliquer cette séquence à un audit d'indexation, une correction ciblée, une migration ou une republication. Adapter l'inventaire à la taille du site et déclarer la couverture ; ne pas déclencher une stratégie complète pour une correction technique.

Pour les contrôles Google/Bing communs — états, preuves, hypothèses et comparaison — consulter la [checklist Google et Bing](google-bing-checklist.md). Cette séquence conserve son rôle de parcours de publication et d'indexation.

## Établir la version réellement publique

Pour chaque domaine, noter propriété Search Console exacte, dépôt, branche principale et SHA, PR ouverte et état draft/fusion, hébergeur/projet existant, dernier déploiement et date. Une PR, un commit poussé, un build réussi ou un déploiement de preview ne prouve pas la publication sur le domaine final.

Comparer le sitemap public et les pages/ressources servies avec la branche principale et le paquet candidat. Inventorier les URL conservées, ajoutées, retirées, les contenus et les interactions mobiles. Si la production est plus récente que les sources, préserver les ajouts avant toute republication. Un snapshot public peut servir de sauvegarde vérifiable et de base statique, mais ne constitue pas une reconstruction des sources originales : documenter la limite, les empreintes et la commande de livraison sûre. Ne pas parcourir des profils privés ou des chemins historiques hors du périmètre autorisé pour rechercher ces sources.

## Vérifier le paquet et le domaine final

Contrôler l'origine absolue HTTPS dans canonical, og:url, identifiants/URLs JSON-LD et chaque loc du sitemap, ainsi que les liens et robots.txt. Détecter localhost, adresse loopback, preview ou ancien domaine. Vérifier le chargement réel des variables dans la configuration du framework et dans le script de build de production ; un fichier .env présent ne démontre pas qu'il est chargé. Échouer explicitement en cas de configuration de publication incohérente.

Vérifier HTTP, redirections d'hôte/protocole, 404 réelle, meta robots, X-Robots-Tag, ressources anonymes, contenu HTML/rendu et maillage. Conserver les noindex intentionnels : favoris personnels, utilitaires, pages privées ou choix éditorial documenté. Ne pas transformer toute exclusion en défaut. Les exclure du sitemap indexable. Préserver consentement Analytics et fonctionnalités existantes.

Après publication autorisée, revérifier ces contrôles sur le domaine public, avec statut HTTP et date, et relever l'identifiant du déploiement effectif. Conserver le précédent déploiement pour rollback. Réutiliser l'hébergement et les variables existants ; ne pas créer un nouveau projet sans nécessité. Une demande explicite « corrige et publie » autorise les corrections et la publication dans ce périmètre : ne pas redemander la même permission. Un audit seul reste en lecture seule.

## Interpréter Search Console avec les dates

Lire la date de mise à jour du rapport global, les motifs et validations, puis inspecter les URL prioritaires et un échantillon des URL exclues. Pour chaque inspection, noter présence dans Google, dernière exploration, accès/fetch, indexation autorisée, canonical déclarée et canonical choisie par Google. Un rapport global ancien « explorée, actuellement non indexée » peut coexister avec une inspection individuelle récente « indexée » : garder les deux observations datées, ne pas compter le motif ancien comme état individuel actuel.

Séparer inspection des données d'index, test en direct (indexabilité actuelle), demande d'indexation (soumission), réception/lecture de sitemap et validation du motif. Aucun test live, 200, sitemap accepté ou recherche site: ne prouve l'indexation de toutes les URL. Une canonical correcte reste un signal et non une garantie de sélection par Google.

Après correction publiée, contrôler le sitemap existant et quelques URL prioritaires. Soumettre une mise à jour utile ou demander une exploration ciblée si autorisé et justifié ; ne pas renvoyer toutes les URL inchangées. Ne pas relancer une validation déjà en cours. Ne pas demander la validation d'un noindex conservé volontairement. Si les données d'index sont anciennes, conclure « correction publique vérifiée ; réexploration/rapport en attente », avec une prochaine revue proposée à J+3/J+7, sans programmer automatiquement.

## Diagnostic par motif Search Console

Relever la propriété, la date du rapport, le filtre de sitemap éventuel et le périmètre des URL canoniques que le site souhaite indexer. Échantillonner les URL prioritaires et les gabarits concernés pour chaque motif. Consigner la couverture de l’échantillon et les exclusions intentionnelles. Si Search Console est inaccessible, relever les constats publics vérifiables et laisser l’état et le motif Google inconnus.

| Motif observé | Vérification et décision |
|---|---|
| Détectée, actuellement non indexée | Dater la publication et la première apparition dans le rapport si elle est connue. Vérifier les liens internes explorables, l’entrée dans le sitemap et l’état du crawl de l’hôte. Si un ensemble important d’URL prioritaires reste dans cet état, recouper avec les statistiques d’exploration, les erreurs serveur et les journaux disponibles. |
| Explorée, actuellement non indexée | Vérifier la date de dernière exploration et le rendu disponible. Examiner le contenu réellement accessible, les doublons proches, l’apport propre et le maillage des pages prioritaires. Comparer à un gabarit indexé comparable si possible. Le motif seul ne permet pas d’établir une cause technique ou éditoriale. |
| Doublon ou canonique choisie différente | Inspecter l’URL et la canonique retenue si elle est accessible. Comparer contenu, redirections, canonique déclarée, sitemap et liens internes. Si les deux pages ont des fonctions distinctes, vérifier que leur différence est visible dans le contenu servi. Si la canonique retenue est celle voulue, consigner l’exclusion attendue. |
| Blocage par robots.txt, noindex ou erreur d’accès | Vérifier l’objectif d’indexation, le statut HTTP et les redirections, robots.txt, meta robots et X-Robots-Tag. Pour une soft 404, comparer le contenu et le statut renvoyé. En cas d’erreur intermittente, examiner l’historique du crawl et les journaux disponibles. Google doit pouvoir explorer une page pour lire son noindex. |
| Redirection, page alternative ou autre exclusion voulue | Vérifier la destination ou la directive et sa cohérence avec l’inventaire indexable. Consigner l’exclusion attendue et vérifier l’état de la destination si elle doit être indexée. |

Traiter le budget de crawl comme une hypothèse à étayer, notamment par un problème de disponibilité, des réponses 429/5xx répétées ou un inventaire d’URL parasites réellement explorées. Un volume d’exclusions ou un statut « détectée » isolé ne suffit pas. Une règle robots.txt se justifie par les URL qu’elle doit empêcher d’explorer.

Restituer une ligne par motif et groupe homogène avec le format `Motif et date du rapport | URL inspectées | preuve datée ou hypothèse à vérifier | action ou exclusion attendue | contrôle après correction`. Contrôler d’abord la version publiée et dater le test actuel. Relever ensuite le nouvel état d’index ou la canonique choisie quand l’inspection reflète une exploration postérieure à la correction. Si elle est encore en attente, garder ce statut dans le bilan.

Sources vérifiées le 29 novembre 2026. [Rapport d’indexation](https://support.google.com/webmasters/answer/7440203?hl=fr) · [Inspection d’URL](https://support.google.com/webmasters/answer/9012289?hl=fr) · [Diagnostic des canoniques](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) · [Budget de crawl](https://developers.google.com/crawling/docs/crawl-budget)

## Preuve minimale de clôture

Par domaine : SHA fusionné, déploiement effectif, URL/sitemap testés et couverture, erreurs restantes, exclusions intentionnelles, dates des rapports et inspections Google, actions soumises et résultats distincts. Déclarer séparément corrigé localement, fusionné, publié, indexable et indexé observé. Ne jamais annoncer l'indexation complète sans preuve couvrant cette population. Vérifier les procédures actuelles dans les documentations officielles Google et de l'hébergeur avant action.
