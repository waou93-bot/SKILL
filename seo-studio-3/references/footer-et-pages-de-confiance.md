# Pied de page et pages de confiance

Lire la [référence de seo-footer](../../seo-footer/references/footer-et-pages-de-confiance.md) si disponible. La copie ci-dessous sert uniquement au repli. Conserver la politique de liens sortants de Studio 3.

## Objectif

Utiliser le pied de page pour aider les visiteurs à explorer le site, comprendre qui le publie, comment ses contenus sont produits et comment le contacter. Il complète l'architecture et le parcours commercial ; il ne remplace ni les liens contextuels, ni la qualité des pages, ni une preuve d'expérience.

Adapter les modules à la niche, au modèle de site, au pays, aux revenus, aux données réellement collectées et aux opérations réellement menées. Ne pas créer des pages pour remplir une liste. Une page absente, sans contenu vérifiable ou sans propriétaire doit rester exclue ou explicitement en brouillon.

## Principes impératifs

- Décrire le travail réellement effectué. Le mot « analyse » doit préciser ce qui a été examiné ; le mot « test » est réservé à un protocole réellement exécuté, avec des conditions et résultats documentés.
- Distinguer clairement donnée observée, caractéristique annoncée, avis, interprétation, estimation et résultat de test. Ne pas laisser une formulation générale faire croire qu'une mesure ou une expérience physique a eu lieu.
- Expliquer les critères de classement et de notation : données d'entrée, source et date, sens du critère, normalisation, pondération, formule, arrondi, échantillon, traitement des valeurs manquantes et seuil sous lequel aucun score n'est publié.
- Ne pas inventer auteur, expérience, indépendance, test, partenariat, examen humain, validation d'expert, politique de données ou statut légal. Les intérêts commerciaux et le rôle de l'IA sont divulgués selon les faits réels.
- Une mention de limite explique le périmètre ; elle ne neutralise ni une information erronée, ni une affirmation non étayée, ni une obligation légale. Ne pas utiliser une clause générale pour esquiver la responsabilité éditoriale.
- Dans SEO Studio 3, conserver la règle des liens sortants : les liens publics qui quittent le domaine ne vont qu'à des partenaires commerciaux confirmés. Utiliser les sources non partenaires pour le travail interne ; dans le contenu public, leurs noms, dates ou références peuvent être mentionnés en texte brut si cela reste utile. Ne pas créer d'hyperlien externe pour citer une source non partenaire.
- Le texte juridique dépend du territoire, du statut de l'éditeur, du modèle commercial et des traitements réellement mis en place. Utiliser les faits validés et faire vérifier le texte lorsque la situation l'exige ; ne jamais remplir les champs légaux par supposition.

## Choisir les modules

| Type de site | Modules de confiance généralement utiles | Modules conditionnels |
|---|---|---|
| Comparateur ou site affilié | Qui édite le site, méthode de comparaison, critères de notation, transparence commerciale, contact et corrections | Tests réels, rappels, lexique, prix et état du marché, calculateur, IA, selon ce qui existe vraiment |
| Média ou site éditorial | Équipe/auteurs, politique éditoriale, sources, corrections, contact | Méthodes d'enquête, usage de l'IA, publicité/sponsoring, glossaire |
| Boutique | Identité de l'opérateur, service client, livraison/retours/garantie, conditions de vente et données | Méthode des avis, critères de sélection, rappels produits, outils de choix |
| Service local ou génération de prospects | Entreprise et zones servies, contact réel, méthode de qualification, confidentialité | Prix, calculateur/devis, licences ou certifications réellement détenues, avis vérifiés |
| SaaS ou outil | Éditeur, documentation, support, statut du service, conditions et confidentialité | Sécurité, sous-traitants, données, méthode des calculs, transparence de l'IA |
| Annuaire ou site de données | Périmètre du répertoire, méthode de collecte, couverture, mises à jour et corrections | Sources, statistiques de marché, formulaire de signalement, export ou API |

Ce tableau est un aide-mémoire, pas une obligation. Sélectionner chaque page parce qu'elle répond à une question réelle du visiteur ou à une exigence applicable.

## Structure de pied de page adaptable

Prendre cette structure comme point de départ. Les groupes peuvent être renommés ou réduits ; supprimer les lignes qui ne s'appliquent pas.

```text
[Nom de marque]
[Phrase courte et factuelle : qui le site aide, sur quel sujet et par quel moyen.]
[Éditeur réel ou société, si pertinent et validé]

Explorer
  [Page centrale correspondant à l'offre]
  [2 à 5 hubs ou catégories prioritaires, si réellement utiles]

Guides et outils
  [Hub de guides]
  [Calculateur ou outil actif]
  [Lexique/glossaire si le sujet comporte du jargon]
  [État du marché/données si le jeu de données est décrit et à jour]

Notre démarche
  Qui sommes-nous
  Méthodologie et notation (si le site compare, classe ou recommande)
  Transparence commerciale et IA (selon les faits)
  Corrections et mises à jour

Informations et aide
  Contact
  Mentions légales / informations éditeur (selon le territoire)
  Confidentialité
  Préférences cookies et politique cookies (si des traceurs sont concernés)
  Conditions de vente ou d'utilisation (si elles s'appliquent)
  Accessibilité (si applicable ou documentée)

[Modules de niche : rappels/alertes, sécurité, lexique, données ou service client]
[Plan du site HTML, si utile à la navigation]

© [année] [éditeur réel]. [Mention commerciale brève, seulement si le modèle l'exige.]
```

### Règles de sélection et de maillage

- Donner priorité aux destinations de navigation et de confiance qui sont difficiles à trouver autrement. Ne pas transformer le footer en liste exhaustive de mots-clés, filtres, marques, produits ou combinaisons de facettes.
- Garder un seul lien clair vers chaque page, avec un libellé compréhensible hors contexte. Éviter les ancres répétées du type « meilleur [mot-clé] » utilisées uniquement pour pousser des variantes SEO.
- Le plan du site humain liste les pages utiles réellement publiées et les organise par familles. Il n'a pas à reproduire toutes les URLs techniques. Le sitemap XML reste un fichier technique distinct ; l'un ne remplace pas l'autre.
- Le pied de page doit être partagé entre les gabarits. Si une page doit afficher un footer différent, documenter pourquoi ; sinon corriger la source commune.
- Tester le rendu mobile, la navigation clavier, les noms accessibles des régions de navigation, l'ordre de lecture, les liens actifs et les retours visuels. Le footer ne doit pas prendre la place du contenu ou de l'action principale.
- Dans Studio 3, auditer toutes les variantes de footer et leurs destinations sur l'ensemble des routes/gabarits du périmètre, puis contrôler l'absence de liens publics non partenaires.
- Pour une recette complète, vérifier les contrôles applicables de `site-checklist` (notamment sitemap, conformité légale, conditions, bandeau cookies, analytics et contact). Contrôler le consentement réel ; la présence d'une page « Cookies » ne prouve pas que les choix fonctionnent. Inspecter le rendu avec `human-reading` quand une version visuelle est disponible. Ces contrôles ne remplacent pas une validation juridique qualifiée.

## Contrat des pages liées au footer

| Page | Contenu à rendre concret | Garde-fou |
|---|---|---|
| Qui sommes-nous | Éditeur, public servi, mission, compétences et rôle éditorial réels | Pas de récit d'équipe, d'expertise ou d'indépendance inventé |
| Méthodologie | Définition des termes, étapes, critères, calculs, preuves, limites, mises à jour et corrections | Ne pas présenter une analyse documentaire comme un test physique |
| Transparence | Sources de revenu, partenaires réellement actifs, affiliation/sponsoring/publicité, place de ces revenus dans les décisions, rôle de l'IA | Ne pas promettre que la rémunération n'influence rien sans processus vérifiable |
| Rappels ou alertes | Pays, organisme/registre utilisé, date de consultation, référence exacte, modèle/variante, risque et conduite à tenir | Distinguer la reprise ou synthèse interne de l'avis officiel ; respecter la règle de liens sortants partenaire uniquement |
| Lexique | Définitions courtes et cohérentes avec les fiches, filtres, outils et guides | Corriger les définitions spécialisées ; ne pas transformer une hypothèse en définition universelle |
| Mentions légales | Identité et coordonnées réelles de l'éditeur et informations requises pour le cas réel | À compléter selon le territoire et la forme de l'activité ; pas de données fictives |
| Confidentialité | Responsable, catégories de données, finalités, outils/destinataires, durées réellement appliquées, droits et contact | Doit décrire l'implémentation réelle, pas le modèle prévu ou une politique copiée |
| Cookies | Traceurs effectivement présents, finalités, choix, outil de gestion et procédure de modification du consentement | La page de politique ne prouve pas que le bandeau et les choix fonctionnent |
| Contact | Adresse ou formulaire réellement surveillé, objet des demandes, canal de correction | Ne pas publier une adresse personnelle ni annoncer un délai de réponse non tenu |
| Calculateur | Public visé, champs saisis, calcul/formule, sortie, limites et traitement des données | Montrer les hypothèses ; ne pas promettre une recommandation garantie |
| État du marché | Périmètre, définition de chaque compteur, source interne, taille/coverage, date, méthode des statistiques et données absentes | Séparer catalogue recensé, données vérifiées, analyses publiées et offres dont le prix est récent |
| Plan du site | Pages publiques utiles par groupes ; lien XML séparé si proposé | Refléter les routes existantes et éviter de créer des pages pour compléter le plan |

## Trame de page « Méthodologie et notation »

Remplacer les champs entre crochets par des faits validés. Supprimer une section non applicable plutôt que de la garder vide.

```markdown
# Comment nous [analysons / testons / comparons / recommandons]

Dernière révision : [date]. Périmètre : [catégorie, pays, types de produits/services,
nombre d'éléments, période ou version des données].

## Ce que signifie « [analyse/test/avis/score] »
[Définition propre à ce site. Décrire ce qui est examiné et ce qui ne l'est pas.]
[Si aucun test physique n'est effectué : le dire ici clairement, puis distinguer les
caractéristiques annoncées, les observations documentaires et les avis tiers.]

## Notre démarche
1. [Identifier précisément l'objet, la version, la variante ou le périmètre.]
2. [Collecter les données réellement disponibles, avec sources et dates.]
3. [Vérifier les champs critiques et consigner les divergences.]
4. [Comparer les critères selon la même grille.] 
5. [Formuler un verdict conditionnel : pour qui, avec quelles limites, et quelle
   alternative si le besoin diffère.]

## Critères et notation
[Insérer le tableau complet de critères ci-dessous et expliquer le calcul.] 
[Fournir un exemple chiffré réel, vérifiable et représentatif.]

## Données absentes et limites
[Dire ce qui reste inconnu, ce qui n'a pas été observé/testé et comment cela affecte
la comparaison ou le score. Indiquer le seuil d'insuffisance.] 

## Sources, intérêts commerciaux et outils d'IA
[Décrire les familles de sources et leur rôle réel.] 
[Déclarer partenaires, liens rémunérés, publicité et rôle de l'IA selon les faits.] 

## Mises à jour et corrections
[Décrire les déclencheurs, la date visible, le canal de signalement et la manière
de corriger une erreur. N'annoncer un délai que s'il est suivi.]
```

### Grille à remplir pour chaque note

| Critère | Besoin utilisateur couvert | Donnée et source | Vérifiée le | Direction favorable | Normalisation/échelle | Poids | Donnée manquante | Seuil minimal |
|---|---|---|---|---|---|---:|---|---|
| [Critère A] | [Pourquoi il compte] | [champ précis/source] | [date] | [plus/moins/zone] | [formule] | [%] | [exclusion/absence de score] | [justification] |

Publier également :

- l'univers de comparaison et la population incluse, avec les exclusions ;
- la formule complète du score global, l'arrondi, les règles d'égalité et les critères inclus ;
- le nombre de critères renseignés et la couverture des données pour chaque fiche ;
- le seuil de couverture sous lequel le score global est retiré, ainsi que la raison ;
- un exemple calculé avec des valeurs réellement vérifiées et les mêmes règles que sur les fiches ;
- la date du jeu de données et l'effet d'une arrivée, d'un retrait ou d'une correction de données.

Ne jamais remplacer une donnée manquante par zéro, une moyenne ou un score inventé. Si des critères manquants sont exclus du dénominateur, le montrer : la note d'un objet partiellement documenté n'est alors pas directement équivalente à celle d'un objet évalué sur tous les critères. Si la couverture est trop faible ou l'échantillon trop petit pour défendre la formule, publier « non noté » et expliquer pourquoi.

Les seuils et poids se définissent pour la catégorie et l'usage ; aucune formule ci-dessus ne doit être copiée comme règle universelle. Une note relative au catalogue doit être présentée comme telle et datée. Une recommandation dépend du profil et des contraintes : ne pas en faire un « meilleur choix pour tous ».

## Microcopies de footer à adapter

N'utiliser que la variante conforme aux opérations réelles.

**Analyse documentaire sans essai physique**

> Nos comparaisons s'appuient sur [caractéristiques publiées et sources réellement utilisées]. Nous ne testons pas physiquement [périmètre exact]. Une caractéristique annoncée n'est donc pas une performance mesurée. Voir la méthode.

**Affiliation**

> Certains liens vers nos partenaires peuvent nous rémunérer. Les partenaires actifs et l'effet de cette rémunération sur nos sélections sont expliqués dans notre page de transparence.

Ne remplacer la dernière phrase par « n'influence pas nos notes » que si les critères sont définis indépendamment, appliqués de la même manière et vérifiables.

**Usage de l'IA**

> [Étapes précises] sont assistées par des outils d'IA ; [vérification humaine ou autre contrôle] est réalisé lorsque c'est effectivement le cas. Les limites et le périmètre sont détaillés dans notre page de transparence.

**Données ou outil**

> Données relevées le [date], sur [population définie]. [Indicateur] couvre [nombre] éléments renseignés sur [total] ; les éléments non documentés ne sont pas estimés.

Ne pas combiner toutes les microcopies dans le footer si le résultat devient long ou confus. Une phrase courte peut renvoyer vers une page interne de détail.

## Contrôle qualité avant livraison

- Chaque lien correspond à une page réelle, répond au bon statut HTTP, a un libellé clair et apparaît dans le bon groupe.
- Le footer partagé est cohérent entre accueil, hubs, fiches produit, articles, outils et pages de confiance ; les liens ont été testés sur chaque gabarit.
- Le plan HTML correspond aux pages publiées utiles ; routes canoniques, éléments indexables, navigation et sitemap XML ont été comparés si le périmètre le demande.
- L'identité, les dates, les volumes, les formulations sur les tests, les scores, l'IA, les partenaires, les prix et les données personnelles ont des preuves dans les sources du projet.
- Les comptes de catalogue, de données vérifiées, de fiches publiées et de prix récents sont définis et cohérents entre la méthodologie, les fiches, le marché et l'accueil. Un écart de cache ou de date est vérifié avant d'être qualifié d'erreur.
- Aucun texte juridique, statut, partenaire, adresse, source ou formule n'est laissé en placeholder sur le site public. Les pages juridiques sont vérifiées à partir des pratiques réelles et du territoire.
- Les liens publics hors domaine respectent la règle de partenaires confirmés de SEO Studio 3.
- La version mobile est inspectée : ordre de lecture, reflow, contraste, focus clavier et absence de débordement.

## Portée du crawl de référence

Cette trame s'inspire de la structure observée sur les pages [Qui sommes-nous](https://www.quel-robot-tondeuse.fr/qui-sommes-nous/), [Méthodologie](https://www.quel-robot-tondeuse.fr/methodologie/), [Rappels](https://www.quel-robot-tondeuse.fr/rappels/), [Lexique](https://www.quel-robot-tondeuse.fr/lexique/), [Mentions légales](https://www.quel-robot-tondeuse.fr/mentions-legales/), [Politique de confidentialité](https://www.quel-robot-tondeuse.fr/politique-confidentialite/), [Calculateur](https://www.quel-robot-tondeuse.fr/calculateur/), [État du marché](https://www.quel-robot-tondeuse.fr/etat-du-marche/) et [Plan du site](https://www.quel-robot-tondeuse.fr/plan-du-site/). Les corps de pages [Transparence](https://www.quel-robot-tondeuse.fr/transparence/), [Politique cookies](https://www.quel-robot-tondeuse.fr/politique-cookies/) et [Contact](https://www.quel-robot-tondeuse.fr/contact/) n'ont pas été rendus par l'outil de crawl lors de cette revue ; leurs liens et libellés ont été observés dans les footers, mais leur contenu n'est pas évalué ici.

La méthodologie est utile pour sa définition explicite de l'« analyse », la séparation entre promesse constructeur, avis et mesure, l'explication des critères et formules, le traitement des données absentes, l'exemple chiffré et la déclaration d'affiliation, d'IA et de limites. Réutiliser ces principes, jamais les critères, coefficients, formulations ou chiffres propres aux robots tondeuses.

La capture de navigation montre aussi des listes de footer qui varient entre les pages et des compteurs produits qui ne concordent pas toujours dans les données récupérées. Cela peut venir de caches ou de mises à jour à des moments différents ; vérifier l'état live et unifier le composant commun avant de conclure à un défaut de production.
