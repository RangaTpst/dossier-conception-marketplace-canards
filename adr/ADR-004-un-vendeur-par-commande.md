# ADR 004 : Une commande, un seul vendeur, encaissement par la plateforme

* **Statut** : Proposé (à valider avec le client)
* **Date** : 2026-11-20
* **Auteur(s)** : Nicolas Rouille

## 1. Contexte et Problématique

La marketplace réunit plusieurs vendeurs. L'atelier a reporté la commande multi-vendeurs en V2, mais n'a pas tranché le circuit de l'argent : la plateforme encaisse-t-elle, ou l'argent va-t-il directement au vendeur ? Le choix conditionne le paiement, les remboursements, les commissions et la protection de l'acheteur.

## 2. Options Envisagées

* **Option A** : une commande par vendeur. La plateforme encaisse via un prestataire de paiement pour marketplaces, puis verse au vendeur après la réception, moins sa commission.
* **Option B** : un panier multi-vendeurs. Le paiement est réparti entre les vendeurs au moment de l'achat.

## 3. Décision Retenue & Justification

L'option A est retenue pour le MVP.

- **Simplicité :** une commande correspond à un paiement, à un éventuel remboursement et à un versement.
- **Protection de l'acheteur :** le vendeur n'est payé qu'une fois la commande livrée ou retirée, ou 14 jours après l'expédition sans réclamation.
- **Cohérence avec l'atelier :** le multi-vendeurs est déjà prévu en V2.

## 4. Conséquences

* **Impacts Positifs** : machine à états simple, remboursements maîtrisés, commission prélevée automatiquement.
* **Impacts Négatifs / Risques** : un client qui achète chez deux vendeurs passe deux commandes. La plateforme détient temporairement des fonds, ce qui impose un prestataire de paiement adapté aux marketplaces. Ce choix doit être validé par le client (Hot Spot HS3).
