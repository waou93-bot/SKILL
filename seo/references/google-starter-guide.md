# Socle Google Search Central — bonnes pratiques SEO

Source primaire : [Bien débuter en référencement naturel (SEO)](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=fr), Google Search Central. Page française consultée le 8 octobre 2026 ; mise à jour affichée : 18 décembre 2025 UTC. Synthèse adaptée, pas reproduction du guide. Revérifier la documentation officielle pour une règle évolutive. Ce socle concerne Google ; ne pas attribuer automatiquement ses règles aux autres moteurs ou plateformes IA.

## Application proportionnée

Lire cette référence avant stratégie, audit, brief, validation éditoriale ou contrôle après publication. Pour une correction ciblée, retenir uniquement les points applicables. Les recommandations ci-dessous remplacent les recettes rigides contradictoires dans les checklists : un repère éditorial n'est pas une exigence de classement. Ne pas imposer une refonte ou une production massive. Conserver périmètre, design, URLs utiles et autorisations du projet.

## 1. Découverte, accès et état réel

- Vérifier d'abord l'existant : pages déjà découvertes, maillage, CMS et sitemap disponibles. Google découvre principalement les pages via des liens ; un sitemap est une aide facultative, jamais une garantie ni une obligation universelle.
- Comparer contenu accessible aux visiteurs et au robot : contenu utile, CSS, JavaScript et ressources nécessaires au rendu. Examiner les variantes géographiques si pertinentes. Utiliser l'inspection d'URL Search Console quand accessible ; ne pas confondre test en direct, indexation observée et classement.
- Une recherche `site:` fournit un indice ponctuel, pas un inventaire exhaustif. Sans accès aux données, déclarer la limite au lieu d'affirmer qu'une URL est absente de l'index.
- Préserver les exclusions et la confidentialité. `robots.txt` contrôle l'exploration, pas l'authentification ; un `noindex` nécessite d'être lu. Ne jamais ouvrir une page privée pour la rendre découvrable.

## 2. Organisation et doublons

- Navigation logique, URLs lisibles, pages importantes reliées et ancres descriptives. Regrouper les sujets quand cela facilite les usages et la gestion ; les grands sites demandent une attention particulière à l'exploration.
- Choisir sous-domaines ou sous-répertoires selon le produit et la maintenance. Aucun choix universellement supérieur ; ne pas déplacer des URLs établies pour ajouter un mot-clé. Les mots-clés du domaine ou du chemin seuls ont très peu d'effet sur le classement. Le TLD peut avoir une pertinence géographique, sans bonus générique.
- Distinguer duplication interne et copie abusive d'autrui. Les doublons internes ne constituent pas automatiquement une pénalité ou une action manuelle ; ils peuvent brouiller l'expérience et gaspiller l'exploration. Consolider seulement avec diagnostic : redirection pertinente si la variante peut disparaître, canonical si elle doit rester accessible. Google peut choisir sa propre canonique ; une balise n'est pas une garantie et n'est pas obligatoire sur toute page.

## 3. Contenu et expérience

- Répondre au besoin réel avec un texte naturel, lisible, organisé, original, fiable et maintenu. Exiger des preuves vérifiables et un apport propre ; une simple reformulation des concurrents ne suffit pas.
- Anticiper le vocabulaire des novices et des spécialistes sans décliner toutes les variantes ni répéter mécaniquement les mots-clés. Pas de densité cible, de longueur minimale magique, de mot-clé obligatoire dans les 100 premiers mots ou de quota de pages.
- Employer des titres de section utiles et une hiérarchie accessible. Aucun nombre idéal de titres ni règle universelle « un seul H1 » pour le classement Google. Une structure sémantique reste utile à la lecture et aux lecteurs d'écran.
- Ne pas masquer le contenu derrière des annonces ou interstitiels gênants. Évaluer l'expérience sur les pages réelles.
- Expérience, expertise, autorité et confiance guident la qualité ; E-E-A-T n'est pas un facteur de classement unique ni un score Google à fabriquer.

## 4. Liens, titres et extraits

- Ajouter les liens internes et externes quand ils aident à découvrir, comprendre ou vérifier. Vérifier les destinations et la fiabilité des sources, rédiger des ancres explicites, traiter les liens utilisateurs ou non cautionnés avec `nofollow` ou une annotation appropriée selon les règles actuelles. Aucun quota de liens ni profondeur universelle de trois clics.
- Écrire un `<title>` distinct, clair, concis et fidèle à chaque page. Google peut générer le lien de titre à partir de plusieurs éléments. Les plages de caractères sont des repères de rédaction, pas des exigences ou une garantie d'affichage.
- Une meta description résume les points utiles de la page en peu de phrases, sans tromperie ni bourrage. Google peut utiliser le contenu réel pour l'extrait ; aucune longueur fixe ou formulation ne garantit le snippet affiché. Les meta keywords ne servent pas au classement Google.

## 5. Images, vidéos et résultats enrichis

- Images nettes, pertinentes, placées près du texte qui les explique ; texte alternatif bref décrivant l'image et sa relation au contenu, sans accumulation de mots-clés. Respecter l'accessibilité des images décoratives avec `alt=""` ; ne pas inventer une description informative.
- Si une vidéo est le contenu principal, prévoir une page dédiée avec texte pertinent, titre et description descriptifs. Appliquer les exigences officielles vidéo actuelles pour un audit spécialisé.
- Les données structurées doivent correspondre au contenu visible et aux types éligibles. Leur validation peut établir une éligibilité, jamais garantir un résultat enrichi.

## 6. Promotion et mesure

- Proposer une promotion utile à une audience réelle : communauté, partenariats, communication en ligne ou hors ligne, bouche-à-oreille. Pas de spam, de réseau de liens manipulateur ni de campagne automatique créée par cette référence. Les newsletters nécessitent les autorisations adaptées.
- Conserver baseline, date, pages modifiées et contrôles d'acceptation. Les effets peuvent apparaître en quelques heures ou plusieurs mois ; prévoir généralement quelques semaines avant d'évaluer, adapter au volume observé. Distinguer correction technique réussie et résultat de recherche observé ; certaines modifications n'auront aucun effet notable.
- Mesurer via Search Console et les données autorisées : découverte/indexation, impressions, clics et actions utiles sont distincts. Aucun classement, trafic, délai d'indexation ou revenu garanti. PageRank n'est qu'un élément parmi de nombreux signaux ; ne pas réduire l'audit aux backlinks.

## Critères de restitution

Pour chaque point applicable, consigner URL ou fichier, observation et preuve datée, statut `VERIFIE` / `A_CORRIGER` / `NON_VERIFIE` / `NON_APPLICABLE`, raison, action ciblée et méthode de recontrôle. Séparer défaut démontré, recommandation éditoriale et hypothèse de résultat. Une lecture de documentation ou un test de fichiers ne prouve pas l'application à un site, la découverte du skill par l'hôte ni un gain SEO.