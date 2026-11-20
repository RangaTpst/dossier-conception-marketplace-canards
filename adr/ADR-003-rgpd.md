# ADR 003 : Stratégie de conformité RGPD

* **Statut** : Accepté
* **Date** : 2026-11-20
* **Auteur(s)** : Nicolas Rouille

## 1. Contexte et Problématique

Le RGPD s'impose à la plateforme. En atelier, le client refusait le bandeau de cookies (« ça fait fuir les gens ») et voulait récupérer les informations des visiteurs : il a fallu lui rappeler que ces règles sont obligatoires. La plateforme traite des données personnelles (nom, e-mail, téléphone, adresses) et des paiements. Elle doit aussi conserver les pièces comptables, même après la suppression d'un compte.

## 2. Options Envisagées

* **Option A** : outils de mesure d'audience et de marketing classiques, avec un bandeau de consentement
* **Option B** : protection des données dès la conception, sans traceur soumis à consentement

## 3. Décision Retenue & Justification

L'option B est retenue.

- **Aucun traceur soumis à consentement dans le MVP :** la mesure d'audience passe par un outil exempté de consentement. La demande du client est ainsi respectée sans enfreindre le RGPD.
- **Minimisation :** seuls le nom et l'e-mail sont obligatoires. Le téléphone est facultatif, et l'adresse n'est demandée qu'en cas de livraison.
- **Sécurité :** mots de passe hachés avec bcrypt, échanges en HTTPS, aucune donnée bancaire stockée (le prestataire de paiement les traite).
- **Droit à l'effacement :** le compte est anonymisé, et les commandes sont conservées pour les obligations comptables.
- **Durées de conservation :** les comptes inactifs depuis 3 ans sont purgés, et les pièces comptables sont conservées 10 ans.
- **Mailing marketing :** uniquement avec un consentement explicite (opt-in).

## 4. Conséquences

* **Impacts Positifs** : pas de bandeau, conformité démontrable, surface d'attaque réduite.
* **Impacts Négatifs / Risques** : les statistiques d'audience sont plus limitées. Les outils de marketing ciblé (retargeting) sont exclus du MVP. Les tâches de purge et d'anonymisation doivent être développées et testées.
