# ADR 001 : Choix de PostgreSQL pour la persistance des données

* **Statut** : Accepté
* **Date** : 2026-11-20
* **Auteur(s)** : Nicolas Rouille

## 1. Contexte et Problématique

La marketplace gère de l'argent (paiements, remboursements, versements aux vendeurs) et un stock limité : souvent un seul exemplaire par canard. Deux clients ne doivent pas pouvoir acheter le même dernier canard, et un montant payé ne doit jamais être perdu ou compté deux fois. Le modèle de données est fortement relationnel : utilisateurs, boutiques, produits, commandes, lignes et paiements.

## 2. Options Envisagées

* **Option A** : base relationnelle PostgreSQL
* **Option B** : base orientée documents MongoDB

## 3. Décision Retenue & Justification

PostgreSQL est retenu.

- **Transactions ACID et verrous :** la réservation du stock et la création de la commande se font dans une même transaction, avec un verrou pessimiste sur le produit (RG5).
- **Intégrité portée par la base :** clés étrangères, contraintes d'unicité (numéro de commande, référence de paiement) et contrôles de valeurs (prix positif, stock jamais négatif).
- **Montants exacts :** le type `DECIMAL(10,2)` évite les erreurs d'arrondi.
- **Adéquation au modèle :** le MCD se traduit directement en 10 tables.
- **Compétences de l'équipe :** PostgreSQL et TypeORM sont déjà utilisés dans le module Back-End.

La flexibilité de MongoDB pour un catalogue hétérogène n'est pas nécessaire : les produits ont tous la même structure.

## 4. Conséquences

* **Impacts Positifs** : cohérence financière garantie par la base, requêtes de suivi simples (jointures), migrations versionnées.
* **Impacts Négatifs / Risques** : un schéma rigide impose une migration à chaque nouvel attribut produit. Les verrous peuvent ralentir les ventes très simultanées d'un même produit, ce qui reste un risque faible pour ce volume.
