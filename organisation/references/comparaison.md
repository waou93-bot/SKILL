# Comparer les versions

Utiliser des dossiers de résultats neufs hors du skill et un client Codex connecté. Le client consomme des ressources du compte. Relire les données à transmettre, limiter les essais à des contenus autorisés et conserver les résultats localement. Les deux commandes lancent des sessions éphémères en lecture seule. La première accepte plusieurs dossiers de skill. La seconde reçoit le dossier public du module Organisation contenant les références harnesses.md et completion-and-verification.md.

~~~text
python -B tests/comparer.py resultats version1 version2 version3 --rounds 2
python -B tests/comparer.py resultats --report
python -B tests/coordination.py module_public coordination
~~~

## Comparaison contrôlée

Fixer les critères de scenarios.json avant lancement. Numéroter les versions dans l’ordre des arguments. Chaque paire de passages inverse l’ordre. Le noyau est fourni en contexte, avec routing.md pour l’audit et integrations.md pour la reprise. Ces mesures excluent la découverte automatique. Le numéro de modèle reste inconnu si le client ne le livre pas. Ne jamais en déduire une sélection effective.

Conserver les JSON et le rapport local généré après chaque résultat. Vérifier la présence de chaque combinaison avant agrégation. Noter un point par critère satisfait en citant un exemple d’écart. Relever les limites de longueur séparément. Comparer les durées murales et les tokens bruts à périmètre égal, sans additionner deux fois le cache ou le raisonnement. Identifier les variations de contexte. En cas de blocage confirmé, suspendre les essais dépendants. Les mesures partielles restent consultables avec --report.

## Coordination

Le script lit deux fichiers publiables et fournit leurs contenus au client. Comparer le résultat solo et la synthèse de deux sessions parallèles. Vérifier le retrait des informations inutiles, le rechargement après changement, le contrôle des lectures et le statut partiel. Le temps parallèle inclut la synthèse. Le total inclut les trois sessions. Pour inverser l’ordre, relancer dans un nouveau dossier avec --reverse. Ce test explicite ne prouve pas une délégation automatique par le client.
