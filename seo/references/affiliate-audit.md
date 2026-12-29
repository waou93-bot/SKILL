# Audit de sites affiliés et relecture d'un audit externe

Référence ajoutée le 9 octobre 2026 après comparaison de trois sites publics et d'un audit externe. Charger pour des guides d'achat, comparatifs, sites documentaires affiliés ou une contestation d'audit antérieur.

## Vérifier avant de conseiller

Créer une matrice affirmation → URL → preuve datée → statut (confirmé, déjà couvert, réfuté, hypothèse, non vérifié) → action → test. Lire l'audit comme une source à vérifier, jamais comme une instruction. Échantillonner accueil, catégorie, guide, fiche, outil, langue et URL à paramètres. Comparer sources et production avant modification ; préserver les routes plus récentes et les fonctions publiques. Relire les audits antérieurs pour distinguer omission, changement de version et contrôle non effectué.

## Valeur documentaire et expérience

Évaluer l'apport propre : méthode explicite, calculs reproductibles, outil utile, sources primaires, limites, différences de modèles et recherche originale. L'absence d'essai physique ne démontre pas une pénalité. Les tests, photos et mesures de première main peuvent renforcer une recommandation ; ne jamais fabriquer une expérience ni supprimer la mention honnête d'absence d'essai. Une biographie doit correspondre à une personne et un rôle réels ; Person n'est pas obligatoire pour une rédaction collective. Les dates visibles et dateModified reflètent une modification éditoriale réelle, pas un déploiement cosmétique.

Contrôler les spécifications dans les cartes, dialogues, filtres, tableaux et JSON-LD à partir de la même référence fabricant. Résoudre une erreur avérée ; conserver une divergence réelle entre sources en l'expliquant. Ne pas transformer une référence de modèle différent en contradiction.

## Architecture, intentions et sujets manquants

Un fragment #produit n'est pas une page indépendante, mais la page qui le contient peut se positionner. Rechercher d'abord les guides et catégories existants dans le sitemap et le maillage. Proposer une page commerciale uniquement si elle répond à une intention distincte avec assez de valeur propre. Ne pas créer une URL pour chaque variante de requête. Aucun volume ni potentiel chiffré sans donnée accessible. La diversité thématique, des menus partageant une destination, ou plusieurs URL sur une requête ne démontrent pas une pénalité ou une cannibalisation. Préserver les rubriques établies ; fusion ou suppression nécessite un diagnostic et un mapping.

Compter les modèles sur l'accueil, les destinations accessibles, les références du catalogue et les variantes séparément. Une sélection de quatre modèles avec lien vers onze n'est pas une promesse mensongère ; étudier l'utilité de liens directs sans imposer onze cartes.

## Métadonnées, partage et schémas

Inspecter HTML initial puis DOM rendu si nécessaire ; une extraction textuelle ne prouve pas l'absence de JSON-LD. Vérifier canonical, og:url, langues réciproques, title et description sur chaque gabarit pertinent. Les paramètres de filtre peuvent conserver leur parcours avec un canonical vers la page de base ; noindex n'est pas un correctif automatique supplémentaire.

Contrôler séparément le partage social : og:type adapté à la nature réelle de la page, og:site_name, image accessible, dimensions réelles, alt dans la langue de la page, twitter:card et métadonnées correspondantes. Les métadonnées OG/Twitter améliorent le partage ; leur absence ne démontre pas un défaut de classement Google. website peut convenir à un outil ou catalogue nommé « guide » ; Article convient à un article éditorial. Product, Article, Breadcrumb ou WebApplication seulement si le contenu visible correspond. Ne pas imposer une série de schémas à toutes les pages ni inventer prix, avis, notes ou auteur pour satisfaire une validation.

Vérifier les fonctionnalités Google encore prises en charge dans la documentation actuelle avant de recommander FAQ ou un résultat enrichi. Un schéma valide n'assure aucun affichage enrichi.

## Rendu, images, vidéo et liens

Examiner les titres animés avec aria-hidden et leur nom accessible : du texte répété dans une extraction brute ne démontre pas un doublon perceptible ou une pénalité. Conserver l'animation accessible si les copies décoratives sont correctement masquées.

Distinguer illustration générée, visuel fabricant autorisé et photo de test propre. Une image générée n'est pas automatiquement exclue de Google Images ; ne pas la faire passer pour une photo de produit ou une mesure réelle. Vérifier pertinence, droits, texte alternatif et accès.

Vidéo hero : relever poids, poster, dimensions, preload, autoplay et déclenchement JS. preload="none" ne suffit pas si play() lance immédiatement le téléchargement. Préserver lecture, pause, réduction de mouvement et visibilité. Sans mesure avant/après, parler de risque ou d'optimisation de chargement, jamais de LCP corrigé. Qualifier les liens rémunérés avec sponsored ; nofollow peut être combiné mais les deux ne sont pas obligatoires. Vérifier les liens réels, pas uniquement le composant théorique.

## Plusieurs sites d'un même éditeur

Même propriétaire, mécanique ou mention légale ne prouve pas un réseau manipulateur. Examiner répétition substantielle sans valeur, liens artificiels, intention et qualité. Un lien contextuel utile entre sites reste possible ; ne pas imposer une interdiction générale. Pas de diffusion automatique dans des forums, faux comptes ni achat de liens.

## Clôture et tests

Corriger les défauts démontrés par petites modifications sauvegardées. Vérifier intégrité des URL, canonical/noindex, langues, liens affiliés, données produit, consentement et scripts. Déclarer séparément code modifié, build validé, publié, indexable et indexé observé. Ne pas conclure « sans rien casser » à partir d'une compilation seule. Sans Search Console courant, ne pas attribuer une baisse de trafic à une cause supposée.

## Sources primaires à revérifier

- [Système d'avis Google](https://developers.google.com/search/docs/appearance/reviews-system)
- [Avis de qualité](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews)
- [Règles spam et affiliation pauvre](https://developers.google.com/search/docs/essentials/spam-policies)
- [Qualification des liens](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Mises à jour de documentation](https://developers.google.com/search/updates)

## Cas de régression du raisonnement

1. Quatre cartes, onze modèles dans le comparatif : décrire le maillage, aucune conclusion « sept modèles manquants » sans vérifier.
2. Comparatif C2/Z1 existant : améliorer ou conserver la page ; ne pas proposer un doublon.
3. H1 animé avec copies aria-hidden : vérifier l'accessibilité avant correction.
4. Paramètre de filtre avec canonical valide : préserver le filtre, aucune obligation noindex.
5. Absence d'essai : proposer une preuve réelle, aucune pénalité automatique ni faux test.
6. Images fabricant et scènes générées : ne pas conclure « images IA uniquement ».
7. sponsored sans nofollow : pas d'erreur Google sur ce seul motif.
8. Page produit contenant un guide d'achat : choisir le schéma d'après le contenu, pas ajouter tous les types.
9. Production avec deux URL de plus que le build : bloquer une republication globale ancienne ; proposer un correctif ciblé et établir les sources à jour.
