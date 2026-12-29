## Routage, canonical et facettes

Proposer une convention d'URL lisible, stable, en minuscules, avec slugs
normalisés, locale explicite si nécessaire et identifiants stables en base.
Documenter les routes dynamiques, collisions, valeurs inconnues et codes HTTP.
Chaque URL indexable doit avoir une canonical absolue cohérente. Les paramètres
de tri, recherche, filtres et pagination doivent être traités explicitement :
aucune indexation automatique de toutes les permutations. Définir les facettes
indexables uniquement lorsque demande, contenu propre, liens et maintenance sont
établis. Distinguer pagination HTML crawlable et publication des milliers
d'états de filtre.

Inclure les règles de redirection à partir du modèle de page et des historiques
réels ; ne pas rediriger toutes les suppressions vers l'accueil. Préciser
404/410, canonical, robots et sitemap comme signaux cohérents, sans prétendre
qu'un attribut isolé garantit la désindexation.

## Maillage interne

Créer un graphe de liens calculable depuis les relations métier et l'intention :
hubs, catégories parentes, pages sœurs réellement utiles, alternatives,
comparaisons valides et pages de lieu pertinentes. Pour chaque règle, préciser
la source des relations, le nombre/qualité des candidats, les ancres lisibles,
les limites par page, les exclusions, la prévention des liens réciproques
artificiels et les critères de recalcul.

Pseudo-code indicatif :

```text
for page in eligible_pages:
    candidates = related_entities(page)
    candidates += parent_and_hub_pages(page)
    candidates = filter(candidates, published && indexable && distinct_intent)
    ranked = rank(candidates, relevance, evidence, user_path, freshness)
    page.links = diversify(ranked, max_per_section, max_per_page)
    assert every_link_has_valid_target(page.links)
```

Mesurer les pages orphelines, profondeur de clic, liens cassés et couverture des
hubs ; ne pas optimiser uniquement le nombre de liens.

## Sitemaps et découverte

Concevoir un index de sitemaps séparés par familles ou partitions pour pouvoir
les rafraîchir indépendamment. Inclure uniquement les URL canoniques, publiées,
indexables et répondant correctement ; exclure brouillons, paramètres, redirects,
erreurs et `noindex`. Traiter `lastmod` comme la date d'un changement réel de
contenu significatif. Prévoir génération incrémentale, stockage/CDN, validation,
compression si utile, et rapport de couverture par lot.

Pour les limites de taille, la soumission Search Console, l'API, `robots.txt`,
les formats et capacités d'hébergement, consulter les documents Google et du
fournisseur à jour ; ne pas figer des quotas dans le skill. Un sitemap facilite
la découverte, il ne garantit pas le crawl ni l'indexation.

## Performance et fiabilité

Traduire « moins d'une seconde » en protocole mesurable : page et route
représentatives, pays, appareil, cache froid/chaud, percentiles, TTFB, LCP, INP,
CLS, poids transféré, erreurs et limites de collecte. Les métriques de terrain
et de laboratoire répondent à des questions différentes. Éviter toute promesse
universelle de temps.

Privilégier HTML utile rapidement, données minimales, CSS/JS limité, images
dimensionnées, cache CDN et absence de requête bloquante inutile. Définir
budgets, tests de charge proportionnés et alertes. Faire varier les stratégies
de cache selon la fréquence de changement ; inclure les règles de purge et
stale-while-revalidate selon le support réel du stack.
