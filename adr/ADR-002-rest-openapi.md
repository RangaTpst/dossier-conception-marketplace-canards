# ADR 002 : API REST décrite en OpenAPI 3 plutôt que GraphQL

* **Statut** : Accepté
* **Date** : 2026-11-20
* **Auteur(s)** : Nicolas Rouille

## 1. Contexte et Problématique

Le site web, puis l'application mobile en V2, communiquent avec le serveur. Le prestataire de paiement appelle aussi le serveur pour notifier le résultat des paiements. Le contrat doit être écrit avant le développement (API-First), pour que le front et le back avancent en parallèle, et chaque cas d'erreur doit y être documenté.

## 2. Options Envisagées

* **Option A** : API REST décrite en OpenAPI 3 (YAML)
* **Option B** : API GraphQL avec un point d'accès unique

## 3. Décision Retenue & Justification

Une API REST décrite en OpenAPI 3 est retenue.

- **Parcours orientés actions :** le parcours d'achat est une suite d'actions sur des ressources (panier, commande, expédition). Chaque transition de la machine à états a sa route.
- **Contrat vérifiable :** la spécification est validée par un outil (Redocly), génère une documentation HTML et une API simulée (Prism).
- **Codes HTTP explicites :** 400, 401, 403, 404, 409 et 422 portent chacun une règle métier, au format standard RFC 9457.
- **Webhooks :** les notifications du prestataire de paiement sont des appels REST.
- **Exigence du module :** le dossier demande un contrat OpenAPI 3.

GraphQL apporterait de la souplesse pour composer des écrans riches, mais complique la gestion fine des erreurs et du cache, sans besoin avéré dans le MVP.

## 4. Conséquences

* **Impacts Positifs** : contrat lisible par toute l'équipe, documentation et API simulée générées automatiquement, tests de contrat possibles.
* **Impacts Négatifs / Risques** : plusieurs appels peuvent être nécessaires pour un même écran. Une couche GraphQL pourra être ajoutée en V2 si l'application mobile le justifie.
