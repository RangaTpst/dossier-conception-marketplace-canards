# Dossier de conception : Marketplace « Canards »

**Auteur :** Nicolas Rouille, M1 DFS · **Module :** Conception technique et fonctionnelle · **Formateur :** Julien Demettre

**Fonctionnalité clé :** Acheter un canard, de la recherche du produit jusqu'à sa réception.

> **Hypothèses de travail :** plusieurs points restent à trancher par le client (voir le registre des Hot Spots, section 1.4). Lorsqu'une décision était nécessaire pour concevoir, une hypothèse a été retenue et signalée **(H)**. Chacune est réversible et listée en 1.4.

**Annexes jointes :**
- schémas en haute résolution et leurs sources Mermaid, dans le dossier `diagrammes/` ;
- contrat d'API, dans `openapi_marketplace_canards.yaml`.

## Sommaire

1. Compte-rendu d'atelier
2. User Stories priorisées
3. Modèle de données
4. Contrat d'API
5. Plan de tests

## 1. Compte-rendu d'atelier

### 1.1 Contexte et objectifs métier

Le client souhaite une **marketplace multi-vendeurs spécialisée dans la vente de canards**, organisée par catégories.

| Élément | Contenu |
|---|---|
| Catalogue | Canards vivants, canards en plastique, et un produit particulier : le canard espion |
| Marché | France entière toute l'année, clientèle touristique étrangère |
| Objectif | Améliorer le rendement de l'entreprise |
| Supports | Site web (MVP), application mobile (V2) |
| Contraintes | Budget de 600 € négociable, mise en ligne visée début octobre |
| Exigence forte | Conformité RGPD |

L'atelier a servi à **réduire un périmètre initial très ambitieux** (35 langues, livraison mondiale, paiement à plusieurs, « concurrencer Amazon ») à un MVP réaliste, et à faire émerger les zones d'ombre.

**Format :** atelier d'expression des besoins sur tableau blanc collaboratif, un atelier équivalent à l'Event Storming. Les besoins du client ont été reformulés, puis traduits en fonctionnalités, avant que les questions ouvertes soient posées. Le tableau est découpé en deux zones : **MVP** et **V2**.

**Participants**, d'après les signatures des post-its : Julien Demettre, Paul-Emile, Pierre Gaillard et Nicolas Rouille.

### 1.2 Modélisation visuelle

![Tableau de l'atelier, zone MVP](sources/tableau_atelier.png)

La zone **V2** du tableau contient :
- l'application mobile ;
- la connexion SSO via Tinder ;
- la gestion d'objets connectés pour le suivi de caméras ;
- l'objectif « multi vendeur / clients par commande / pays ».

### 1.3 Ce que l'atelier a tranché

| Sujet | Demande initiale | Décision d'atelier |
|---|---|---|
| Supports | Site et application mobile | Site web en MVP, application mobile en V2 |
| Paiement à plusieurs | Plusieurs personnes pour un même canard | **Écarté** |
| Langues | 35 langues | **Français et anglais** |
| Ambition | « Concurrencer Amazon », 10 M€ par mois | Bonne position sur des recherches locales ou ciblées, améliorer le rendement |
| Catégories | Créées par les vendeurs | Gérées par l'administrateur, pour éviter les doublons |
| Commande multi-vendeurs | Implicite | **V2** : en MVP, une commande ne concerne qu'un seul vendeur |
| Musique d'ambiance | Obligatoire | Optionnelle |
| Relecture du code par le neveu du client | Demandée | **Écartée** |

### 1.4 Registre des Hot Spots

#### Résolus ou tranchés pour la conception

| ID | Question | Décision | Statut |
|---|---|---|---|
| HS1 | Où livre-t-on ? | France uniquement pour le MVP. L'international (clientèle touristique) arrive en Release 2. | (H) à confirmer |
| HS2 | Qui détient un canard vivant avant la vente, et qui est responsable en cas de perte ? | Pas de transport d'animaux vivants : **retrait chez le vendeur uniquement**. Le vendeur reste responsable de l'animal jusqu'à la remise. | (H), validation juridique requise |
| HS3 | L'argent passe-t-il par la plateforme ou va-t-il directement au vendeur ? | La plateforme encaisse via un prestataire de paiement adapté aux marketplaces, puis reverse au vendeur après la réception, moins une commission. | (H) à confirmer |
| HS4 | Comment concilier le refus du bandeau de cookies et le RGPD ? | Le MVP n'utilise **aucun traceur soumis à consentement**, ce qui évite le bandeau. La mesure d'audience doit rester dans le cadre des exemptions de la CNIL, à vérifier. Le mailing marketing passe par un opt-in explicite. | Tranché |
| HS5 | Commande multi-vendeurs ? | V2. En MVP, un panier ne contient que les produits d'un seul vendeur. | Tranché en atelier |
| HS6 | Que se passe-t-il si le stock s'épuise pendant un paiement ? | Le stock est réservé 30 minutes à la création de la commande, puis libéré si la commande expire. | Tranché |

#### À résoudre

| ID | Question | Démarche | Interlocuteur |
|---|---|---|---|
| HS7 | Le budget de 600 € couvre-t-il la réalisation, ou seulement les licences et l'hébergement ? | Clarifier, car le périmètre dépasse largement ce montant | Client |
| HS8 | Quel événement motive l'échéance du 10 octobre ? | Savoir si la date est négociable | Client |
| HS9 | Les chèques-vacances sont-ils acceptables sur une marketplace ? | Vérifier les conditions d'affiliation de l'émetteur. Exclu du MVP en attendant (Won't) | Client, émetteur |
| HS10 | Que sont le « canard de 1,80 » et le « canard espion » ? | Les faire décrire par le client. Le canard espion est peut-être lié au suivi de caméras prévu en V2. | Client |
| HS11 | Quels taux de TVA appliquer à chaque catégorie ? | Paramétrer le taux par catégorie et le faire valider | Expert-comptable |
| HS12 | La connexion via Tinder est-elle techniquement possible ? | Étude de faisabilité avant la V2 | Équipe technique |

### 1.5 Dictionnaire de données (Ubiquitous Language)

| Terme | Définition |
|---|---|
| Visiteur | Personne qui consulte le site sans être connectée. |
| Client | Utilisateur connecté qui achète des produits. |
| Vendeur | Utilisateur dont la boutique a été validée par l'administrateur, et qui propose des produits. |
| Administrateur | Membre de l'équipe de la plateforme. Il gère les catégories, valide les vendeurs et modère les produits. |
| Produit | Article mis en vente par un vendeur. Sa nature est soit **vivant**, soit **objet**. |
| Canard vivant | Produit de nature vivante. Il se remet uniquement en main propre chez le vendeur. |
| Canard en plastique | Produit de nature objet, qui peut être expédié. |
| Catégorie | Classement des produits défini par l'administrateur. Elle porte le taux de TVA. |
| Modération | Contrôle d'un produit par l'administrateur avant sa publication. |
| Panier | Sélection en cours d'un client. Elle ne contient que des produits d'**un seul vendeur** et n'engage personne. |
| Commande | Engagement d'achat d'un client auprès d'un vendeur, créé à la validation du panier. |
| Mode de remise | Livraison à une adresse en France, ou retrait chez le vendeur. |
| Paiement | Tentative de règlement d'une commande auprès du prestataire. Une commande peut en avoir plusieurs, en cas d'échec puis de nouvel essai. |
| Commande payée | Commande dont le paiement est confirmé par le prestataire. Le vendeur doit alors la traiter. |
| Expédition | Remise du colis au transporteur par le vendeur, avec un numéro de suivi. |
| Confirmation de réception | Action du client qui clôt une commande livrée et déclenche le versement au vendeur. |
| Commande expirée | Commande non payée dans les 30 minutes. Le stock réservé est libéré. |
| Prix TTC | Prix affiché au client, toutes taxes comprises. La TVA en est déduite selon le taux de la catégorie. |

### 1.6 Posture de facilitation

Le tableau montre comment l'atelier a été conduit, avec quatre gestes de facilitation :

| Geste | Trace sur le tableau | Effet |
|---|---|---|
| Faire émerger la parole brute du client | Post-its bleus : « pas de bar de cookie, ça fait fuir les gens », « mon neveu vérifiera le code » | Le besoin réel apparaît, y compris les demandes irréalistes. |
| Reformuler (écoute active) | Post-its verts sous chaque demande : « 35 langues » devient « FR/EN », « 10 M€ par mois » devient « améliorer le rendement » | Chacun partage le même vocabulaire (Ubiquitous Language) et l'ambition est ramenée à un périmètre réaliste. |
| Questionner plutôt que trancher (neutralité) | Post-its violets : budget, échéance, canards vivants, flux financier | Les ambiguïtés deviennent des Hot Spots tracés (1.4), sans bloquer la séance. |
| Recadrer et prioriser | Post-its barrés, zones MVP et V2 séparées | Les demandes hors périmètre sont reportées, pas niées, et le client garde la main sur la V2. |

**Mon rôle :** j'ai posé les questions de clarification (post-its violets signés nicolas.rouille). J'ai notamment soulevé les points les plus risqués pour la conception : le budget face au périmètre, l'échéance, la responsabilité sur les animaux vivants et le circuit de l'argent.

**Ce que je ferais différemment :**
- **Phase d'écriture silencieuse :** la lancer avant la mise en commun, pour éviter qu'une voix domine.
- **Event Storming :** formaliser le parcours d'achat en Event Storming (événements au passé et timeline) dès l'atelier, au lieu de le reconstruire ensuite.
- **Parking Lot :** l'afficher explicitement sur le tableau pour les questions laissées en suspens.

## 2. User Stories priorisées

### 2.1 Épine dorsale de la fonctionnalité clé

Rechercher → Consulter la fiche → Constituer le panier → Commander et payer → Préparer et expédier (vendeur) → Recevoir

### 2.2 Backlog

| ID | User Story | MoSCoW |
|---|---|---|
| US01 | En tant que visiteur, je veux rechercher un canard par mot-clé, afin de trouver rapidement le produit qui m'intéresse. | Must |
| US02 | En tant que visiteur, je veux filtrer les produits par catégorie et par nature (vivant ou objet), afin de ne voir que ce qui correspond à mon besoin. | Must |
| US03 | En tant que visiteur, je veux consulter la fiche d'un produit (photos, prix TTC, vendeur, mode de remise), afin de décider de l'acheter en connaissance de cause. | Must |
| US04 | En tant que visiteur, je veux créer un compte avec mon nom et mon e-mail (téléphone facultatif), afin de pouvoir commander et suivre mes achats. | Must |
| US05 | En tant que client, je veux ajouter un produit à mon panier, afin de préparer mon achat. | Must |
| US06 | En tant que client, je veux choisir entre la livraison en France et le retrait chez le vendeur, afin de recevoir mon canard de la façon qui me convient. | Must |
| US07 | En tant que client, je veux payer ma commande par carte en ligne, afin de confirmer mon achat de façon sécurisée. | Must |
| US08 | En tant que client, je veux recevoir un e-mail de confirmation de commande, afin d'avoir une trace de mon achat. | Should |
| US09 | En tant que vendeur, je veux voir les commandes payées de ma boutique, afin de les préparer sans délai. | Must |
| US10 | En tant que vendeur, je veux déclarer une commande expédiée (avec son numéro de suivi) ou prête au retrait, afin que le client sache où elle en est. | Must |
| US11 | En tant que client, je veux suivre le statut de mes commandes, afin de savoir quand je recevrai mon canard. | Must |
| US12 | En tant que client, je veux confirmer la réception de ma commande, afin de la clôturer et de déclencher le paiement du vendeur. | Must |
| US13 | En tant que vendeur, je veux annuler une commande payée que je ne peux pas honorer, afin que le client soit remboursé automatiquement. | Must |
| US14 | En tant que client, je veux être prévenu par e-mail de l'expédition, afin de guetter mon colis. | Should |
| US15 | En tant que client, je veux assurer mon colis pendant le transport, afin d'être couvert en cas de perte. | Should |
| US16 | En tant que visiteur, je veux partager un produit sur les réseaux sociaux, afin de le recommander à mes proches. | Could |
| US17 | En tant que client étranger, je veux me faire livrer hors de France, afin d'acheter depuis chez moi. | Should |
| US18 | En tant que client, je veux commander auprès de plusieurs vendeurs en une seule fois, afin de grouper mes achats. | Won't (V2) |
| US19 | En tant que client, je veux payer avec des chèques-vacances, afin d'utiliser ce moyen de paiement. | Won't (HS9) |
| US20 | En tant que client, je veux me connecter avec mon compte Tinder, afin de ne pas créer de mot de passe. | Won't (V2) |
| US21 | En tant que client, je veux payer un canard à plusieurs, afin de partager le prix avec des amis. | Won't (écarté en atelier) |

### 2.3 Vérification INVEST des stories clés

| Critère | US05 | US06 | US07 | US10 | US13 |
|---|---|---|---|---|---|
| **I**ndépendante | Oui, avec des produits de test | Oui, avec un panier de test | Oui, avec une commande de test | Oui, avec une commande payée de test | Oui, avec une commande payée de test |
| **N**égociable | Présentation libre | Présentation du choix libre | Prestataire de paiement discutable | Saisie du suivi libre | Motifs d'annulation discutables |
| **V**aleur | Préparer son achat | Recevoir comme on le souhaite | Achat confirmé | Client informé | Client remboursé |
| **E**stimable | Oui | Oui | Oui | Oui | Oui |
| **S**mall | Oui | Oui | Oui (le webhook est inclus) | Oui | Oui |
| **T**estable | Voir T05 à T08 | Voir T09 à T11 | Voir T12 à T16 | Voir T17 et T18 | Voir T19 |

### 2.4 Règles de gestion

| ID | Règle |
|---|---|
| RG1 | Un panier ne contient que les produits d'un seul vendeur. |
| RG2 | Seuls les produits publiés (modération validée) et en stock peuvent être ajoutés au panier. |
| RG3 | Si le panier contient un canard vivant, le mode de remise est obligatoirement le retrait chez le vendeur. |
| RG4 | Une livraison exige une adresse en France complète. |
| RG5 | Le stock est réservé à la création de la commande et libéré si la commande expire (30 min) ou est annulée. |
| RG6 | Le résultat d'un paiement n'est pris en compte qu'une fois (idempotence) et seulement si sa signature est valide. |
| RG7 | Le total TTC est égal à la somme des lignes (quantité × prix unitaire TTC) plus les frais de livraison. La TVA de chaque ligne vaut TTC × taux / (1 + taux), arrondie au centime. |
| RG8 | Les changements de statut d'une commande respectent la machine à états (section 3.6). Toute autre transition est refusée. |
| RG9 | Le prix et le titre d'un produit sont copiés dans la ligne de commande au moment de la commande. |

### 2.5 Scénarios Gherkin de la story la plus complexe : US07

```gherkin
Fonctionnalité : Payer sa commande (US07)

  Scénario : Paiement accepté (nominal)
    Étant donné qu'une commande "CMD-001" est au statut "En attente de paiement"
    Et que son total TTC est de 24,90 €
    Quand le prestataire confirme le paiement de 24,90 €
    Alors la commande passe au statut "Payée"
    Et le stock réservé est définitivement décompté
    Et le vendeur voit la commande dans ses commandes à traiter

  Scénario : Carte refusée puis nouvel essai (alternatif)
    Étant donné qu'une commande est au statut "En attente de paiement" depuis 5 minutes
    Quand le prestataire refuse le paiement
    Alors la commande reste au statut "En attente de paiement"
    Et le client peut relancer le paiement
    Et le stock reste réservé jusqu'à l'expiration

  Scénario : Délai de paiement dépassé (erreur)
    Étant donné qu'une commande est au statut "En attente de paiement" depuis 30 minutes
    Quand le délai de réservation expire
    Alors la commande passe au statut "Expirée"
    Et le stock réservé est remis en vente

  Scénario : Notification de paiement reçue deux fois (cas limite)
    Étant donné qu'une commande est déjà au statut "Payée"
    Quand le prestataire renvoie la même confirmation de paiement
    Alors aucun nouveau paiement n'est enregistré
    Et la commande reste au statut "Payée"

  Scénario : Notification de paiement falsifiée (erreur)
    Étant donné qu'une commande est au statut "En attente de paiement"
    Quand une notification arrive avec une signature invalide
    Alors la notification est rejetée avec une erreur 400
    Et la commande reste au statut "En attente de paiement"
```

### 2.6 Diagramme d'activité UML : commander et payer

Les étapes d'erreur sont en rouge.

![Diagramme d'activité](diagrammes/activite_acheter.png)

### 2.7 Story Map

| Épine dorsale | Rechercher | Consulter | Panier | Commander et payer | Préparer et expédier | Recevoir |
|---|---|---|---|---|---|---|
| **Release 1 (MVP) : Must** | US01 Recherche<br>US02 Filtres | US03 Fiche produit | US04 Compte<br>US05 Ajout au panier | US06 Mode de remise<br>US07 Paiement CB | US09 Commandes reçues<br>US10 Expédition ou retrait<br>US13 Annulation et remboursement | US11 Suivi<br>US12 Confirmation de réception |
| **Release 2 : Should** | | | | US08 E-mail de confirmation<br>US17 International | US15 Assurance | US14 E-mail d'expédition |
| **Plus tard : Could** | | US16 Partage social | | | | |

**Won't :** US18 multi-vendeurs (V2), US19 chèques-vacances, US20 connexion Tinder (V2), US21 paiement à plusieurs.

**Justification du MVP :** la Release 1 couvre tout le parcours d'achat avec les seules stories sans lesquelles la vente est impossible ou illégale (paiement, remboursement). Les autres ont une solution dégradée : le statut de commande reste visible dans le compte client, et la livraison se limite à la France.

### 2.8 Definition of Ready

Une User Story entre en sprint seulement si toutes les cases sont cochées.

- [ ] Elle respecte le format « En tant que… je veux… afin de… », avec un rôle précis.
- [ ] Elle satisfait les 6 critères INVEST.
- [ ] Ses critères d'acceptation sont rédigés en Gherkin, avec le cas nominal, au moins un cas d'erreur et les cas alternatifs.
- [ ] Ses règles de gestion sont référencées (RGx).
- [ ] Ses maquettes ou wireframes sont validés et annexés.
- [ ] Son impact sur le modèle de données est identifié (tables et colonnes).
- [ ] Les routes d'API concernées existent dans le contrat OpenAPI.
- [ ] Ses dépendances avec d'autres stories sont résolues.
- [ ] Elle est estimée en Story Points par l'équipe.

## 3. Modèle de données

Les noms suivent les conventions du formateur :
- entités au pluriel ;
- associations nommées par un verbe conjugué au présent ;
- dans le MLD, identifiant souligné et clés étrangères préfixées par `#`.

### 3.1 MCD (Merise)

![MCD](diagrammes/mcd.png)

En Merise, la cardinalité s'écrit **du côté de l'entité qu'elle décrit**.

| Association | Côté 1 | Côté 2 | Type | Lecture |
|---|---|---|---|---|
| Gèrent | Utilisateurs (0,1) | Vendeurs (1,1) | 1:1 | Un utilisateur gère au plus une boutique, et une boutique est gérée par un seul utilisateur. |
| Proposent | Vendeurs (0,n) | Produits (1,1) | 1:N | Un vendeur propose 0 à n produits, et un produit appartient à un seul vendeur. |
| Classent | Categories (0,n) | Produits (1,1) | 1:N | Une catégorie classe 0 à n produits, et un produit a une seule catégorie. |
| Possèdent | Utilisateurs (0,1) | Paniers (1,1) | 1:1 | Un utilisateur possède au plus un panier, et un panier appartient à un seul utilisateur. |
| Regroupent | Paniers (0,n) | Lignes_panier (1,1) | 1:N | Un panier regroupe 0 à n lignes, et une ligne appartient à un seul panier. |
| Désignent | Produits (0,n) | Lignes_panier (1,1) | 1:N | Une ligne de panier désigne un seul produit. |
| Enregistrent | Utilisateurs (0,n) | Adresses (1,1) | 1:N | Un utilisateur enregistre 0 à n adresses. |
| Passent | Utilisateurs (0,n) | Commandes (1,1) | 1:N | Un utilisateur passe 0 à n commandes, et une commande a un seul client. |
| Reçoivent | Vendeurs (0,n) | Commandes (1,1) | 1:N | Un vendeur reçoit 0 à n commandes, et une commande concerne un seul vendeur (RG1). |
| Desservent | Adresses (0,n) | Commandes (0,1) | 1:N | Une commande est livrée à au plus une adresse : aucune en cas de retrait. |
| Comportent | Commandes (1,n) | Lignes_commande (1,1) | 1:N | Une commande comporte au moins une ligne. |
| Concernent | Produits (0,n) | Lignes_commande (1,1) | 1:N | Une ligne de commande concerne un seul produit. |
| Règlent | Commandes (0,n) | Paiements (1,1) | 1:N | Une commande donne lieu à 0 à n tentatives de paiement, et un paiement règle une seule commande. |

**Pourquoi des entités `Lignes_panier` et `Lignes_commande` ?** Une ligne de commande fige le prix, le titre et le taux de TVA au moment de l'achat (RG9). Une simple association porteuse d'attributs serait insuffisante, et les lignes de panier suivent le même modèle par symétrie.

### 3.2 MLD textuel

- **utilisateurs** (<u>id</u>, nom, email, telephone, mot_de_passe_hash, role, actif, cree_le)
- **vendeurs** (<u>id</u>, #utilisateur_id, nom_boutique, siret, statut, frais_livraison, ville_retrait, cree_le)
- **categories** (<u>id</u>, nom, taux_tva)
- **produits** (<u>id</u>, #vendeur_id, #categorie_id, titre, description, nature, prix_ttc, stock, statut_moderation, cree_le)
- **paniers** (<u>id</u>, #utilisateur_id, maj_le)
- **lignes_panier** (<u>id</u>, #panier_id, #produit_id, quantite)
- **adresses** (<u>id</u>, #utilisateur_id, destinataire, ligne1, ligne2, code_postal, ville, pays, archivee)
- **commandes** (<u>id</u>, numero, #utilisateur_id, #vendeur_id, #adresse_id, statut, mode_remise, frais_livraison, total_tva, total_ttc, transporteur, numero_suivi, cree_le, expire_le)
- **lignes_commande** (<u>id</u>, #commande_id, #produit_id, titre_produit, quantite, prix_unitaire_ttc, taux_tva)
- **paiements** (<u>id</u>, #commande_id, montant, statut, reference_prestataire, cree_le)

**Règles de passage du MCD au MLD :**
- **Association 1:N :** la clé étrangère va du côté (1,1). Du côté (0,1), comme `#adresse_id`, elle peut être nulle.
- **Association 1:1 :** clé étrangère et contrainte d'unicité (`vendeurs.utilisateur_id`, `paniers.utilisateur_id`).
- **Bilan :** les 10 entités donnent 10 tables. Le modèle n'a aucune association N:N, puisque les lignes sont des entités.

### 3.3 MPD (PostgreSQL)

Mermaid n'accepte pas les parenthèses dans les types : `VARCHAR_150` correspond à `VARCHAR(150)` et `DECIMAL_10_2` à `DECIMAL(10,2)`. Les liens suivent la notation en pattes de corbeau, où le symbole se place du côté de l'entité qu'il compte.

![MPD](diagrammes/mpd.png)

### 3.4 Correspondance des notations

| Merise | UML | Pattes de corbeau | Sens |
|---|---|---|---|
| 0,1 | 0..1 | `o\|` | Zéro ou un |
| 1,1 | 1 | `\|\|` | Exactement un |
| 0,n | 0..* | `o{` | Zéro ou plusieurs |
| 1,n | 1..* | `\|{` | Au moins un |

### 3.5 Contraintes d'intégrité

| Table | Contraintes |
|---|---|
| utilisateurs | `email` unique et non nul, `role` parmi CLIENT, VENDEUR ou ADMIN, `telephone` facultatif |
| vendeurs | `utilisateur_id` unique, `statut` parmi PENDING, APPROVED ou SUSPENDED, `frais_livraison >= 0`, `siret` de 14 chiffres s'il est renseigné |
| categories | `nom` unique, `0 <= taux_tva < 1` |
| produits | `prix_ttc > 0`, `stock >= 0`, `nature` parmi LIVE ou OBJECT, `statut_moderation` parmi PENDING_REVIEW, PUBLISHED ou REJECTED |
| paniers | `utilisateur_id` unique |
| lignes_panier | `quantite` entre 1 et 20, unicité de (`panier_id`, `produit_id`), produits d'un seul vendeur (RG1, contrôle applicatif) |
| adresses | `code_postal` de 5 chiffres, `pays = 'FR'` en MVP (RG4). Une adresse utilisée par une commande est archivée, jamais supprimée. |
| commandes | `numero` unique, `statut` conforme à la machine à états (RG8), `mode_remise` parmi DELIVERY ou PICKUP, `adresse_id` non nul si DELIVERY, `total_ttc >= 0` |
| lignes_commande | `quantite >= 1`, `prix_unitaire_ttc` et `taux_tva` copiés à la commande (RG9) |
| paiements | `reference_prestataire` unique (idempotence, RG6), `montant > 0`, `statut` parmi PENDING, SUCCEEDED, FAILED ou REFUNDED |

**Suppressions :** les clés étrangères sont en `ON DELETE RESTRICT`. On ne supprime ni un produit ni un utilisateur qui figure dans une commande : on le désactive ou on l'anonymise.

**Concurrence :** la réservation du stock (RG5) se fait dans une transaction, avec un verrou pessimiste sur les lignes `produits` concernées. Deux clients ne peuvent donc pas acheter le dernier exemplaire en même temps.

### 3.6 Machine à états d'une commande (UML)

![Machine à états](diagrammes/etats_commande.png)

| Code | Libellé | Transitions autorisées |
|---|---|---|
| PENDING_PAYMENT | En attente de paiement | PAID, EXPIRED, CANCELLED |
| PAID | Payée | SHIPPED, READY_FOR_PICKUP, CANCELLED (avec remboursement) |
| SHIPPED | Expédiée | DELIVERED |
| READY_FOR_PICKUP | Prête au retrait | COLLECTED |
| DELIVERED | Livrée | Aucune (état final) |
| COLLECTED | Retirée | Aucune (état final) |
| CANCELLED | Annulée | Aucune (état final) |
| EXPIRED | Expirée | Aucune (état final) |

### 3.7 Exigences non fonctionnelles

#### RGPD (Privacy by Design)

| ID | Exigence | Vérification |
|---|---|---|
| NF1 | **Minimisation :** les données collectées se limitent au nom, à l'e-mail, à l'adresse de livraison (seulement en cas de livraison) et au téléphone, facultatif. | Revue du modèle (3.2) |
| NF2 | **Mots de passe :** ils sont hachés avec bcrypt ou Argon2 et limités à 72 octets. | Revue de code, test T23 |
| NF3 | **Chiffrement en transit :** tous les échanges passent en HTTPS. | Scan de configuration |
| NF4 | **Données bancaires :** elles ne sont jamais stockées ni journalisées, car le prestataire de paiement les traite. | Revue du modèle et des journaux |
| NF5 | **Cookies :** aucun traceur soumis à consentement en MVP (HS4). | Audit des cookies |
| NF6 | **Droit à l'effacement :** le compte est anonymisé (nom, e-mail, téléphone, adresses), mais les commandes sont conservées pour les obligations comptables. | Test T24 |
| NF7 | **Durées de conservation :** les comptes inactifs sont purgés après une durée à fixer (hypothèse : 3 ans), et les pièces comptables sont conservées selon la durée légale. | À valider (HS11) |
| NF8 | **Accès aux données :** un client ne voit que ses commandes et un vendeur que celles de sa boutique (protection BOLA). | Tests T20 et T21 |

#### Performance et accessibilité

| ID | Exigence | Vérification |
|---|---|---|
| NF9 | La recherche de produits répond en moins de 300 ms en moyenne pour 50 requêtes par seconde. | Test de charge |
| NF10 | Le site supporte 1 000 utilisateurs connectés simultanément sans erreur serveur. | Test de montée en charge |
| NF11 | Le parcours d'achat respecte le niveau AA des WCAG 2.1 (RGAA) : contraste de 4,5:1 minimum, libellés et `aria-label`, navigation complète au clavier. | Audit d'accessibilité, test T25 |

## 4. Contrat d'API

Le contrat complet est dans **[openapi_marketplace_canards.yaml](openapi_marketplace_canards.yaml)** (OpenAPI 3.0.3, 19 opérations). Il a été validé avec Redocly CLI, sans erreur.

| Méthode et route | Rôle | US | Codes d'erreur |
|---|---|---|---|
| `GET /categories` | Lister les catégories | US02 | |
| `GET /products` | Rechercher et filtrer | US01, US02 | 400 |
| `GET /products/{productId}` | Fiche produit | US03 | 404 |
| `POST /auth/register` | Créer un compte | US04 | 400, 409 |
| `POST /auth/login` | Se connecter | US04 | 400, 401 |
| `GET /cart` | Consulter son panier | US05 | 401 |
| `POST /cart/items` | Ajouter au panier | US05 | 400, 401, 404, 409 (autre vendeur), 422 (stock) |
| `DELETE /cart/items/{itemId}` | Retirer du panier | US05 | 401, 404 |
| `POST /orders` | Créer la commande et obtenir l'URL de paiement | US06, US07 | 400 (dont adresse hors France), 401, 409 (panier vide), 422 (stock, canard vivant) |
| `GET /orders` | Mes commandes | US11 | 401 |
| `GET /orders/{orderId}` | Détail d'une commande | US11 | 401, 403, 404 |
| `POST /orders/{orderId}/cancel` | Annuler avant le paiement | | 401, 403, 404, 409 |
| `POST /orders/{orderId}/confirm-receipt` | Confirmer la réception | US12 | 401, 403, 404, 409 |
| `POST /webhooks/payments` | Résultat du paiement | US07 | 400 (signature) |
| `GET /seller/orders` | Commandes du vendeur | US09 | 401, 403 |
| `POST /seller/orders/{orderId}/ship` | Déclarer l'expédition | US10 | 400, 401, 403, 404, 409 |
| `POST /seller/orders/{orderId}/ready-for-pickup` | Déclarer prête au retrait | US10 | 401, 403, 404, 409 |
| `POST /seller/orders/{orderId}/collected` | Confirmer la remise | US10 | 401, 403, 404, 409 |
| `POST /seller/orders/{orderId}/cancel` | Annuler et rembourser | US13 | 400, 401, 403, 404, 409 |

**Conventions du contrat :**
- les erreurs ont un format unique `{ code, message }` ;
- le code 409 signale une transition interdite par la machine à états (RG8) ;
- le code 403 signale l'accès à la ressource d'un autre utilisateur ;
- les montants sont en euros TTC, toujours calculés par le serveur.

## 5. Plan de tests

**Niveaux :**
- **U (unitaire) :** domaine et règles métier ;
- **I (intégration) :** API et base de données ;
- **E2E (bout en bout) :** parcours dans le navigateur.

| ID | Exigence | Type | Niveau | Préconditions | Action | Résultat attendu |
|---|---|---|---|---|---|---|
| T01 | US01 | Nominal | I | 3 produits publiés, dont 1 contenant « jaune » | `GET /products?q=jaune` | 200, 1 résultat |
| T02 | US01, RG2 | Erreur | I | 1 produit en attente de modération | Recherche de ce produit | Le produit n'apparaît pas |
| T03 | US02 | Alternatif | I | Produits vivants et objets | `GET /products?nature=LIVE` | Seuls les canards vivants |
| T04 | US03 | Erreur | I | | `GET /products/{id inconnu}` | 404 |
| T05 | US05 | Nominal | I | Client connecté, produit en stock | `POST /cart/items` (quantité 2) | 201, total = 2 × prix TTC |
| T06 | US05, RG1 | Erreur | I | Panier contenant un produit du vendeur A | Ajout d'un produit du vendeur B | 409 `CART_SINGLE_SELLER` |
| T07 | US05 | Erreur | I | Client connecté | Ajout avec une quantité de 0 | 400 |
| T08 | US05, RG2 | Erreur | I | Produit avec un stock de 1 | Ajout avec une quantité de 3 | 422 `INSUFFICIENT_STOCK` |
| T09 | US06 | Nominal | I | Panier d'objets | `POST /orders` en DELIVERY avec une adresse en France | 201, statut PENDING_PAYMENT, frais de livraison inclus |
| T10 | US06, RG3 | Erreur | I | Panier contenant un canard vivant | `POST /orders` en DELIVERY | 422 `LIVE_DUCK_PICKUP_ONLY` |
| T11 | US06, RG4 | Erreur | I | Panier d'objets | `POST /orders` en DELIVERY avec une adresse en Belgique | 400 (pays non autorisé) |
| T12 | US07 | Nominal | I | Commande PENDING_PAYMENT | Webhook « paiement réussi » signé | Commande PAID, stock décompté |
| T13 | US07 | Alternatif | I | Commande PENDING_PAYMENT | Webhook « paiement refusé » | Statut inchangé, nouvel essai possible |
| T14 | US07, RG5 | Erreur | U | Commande créée il y a 30 min | Tâche d'expiration | Commande EXPIRED, stock libéré |
| T15 | US07, RG6 | Cas limite | I | Commande PAID | Même webhook rejoué | Aucun nouveau paiement, statut inchangé |
| T16 | US07, RG6 | Erreur | I | Commande PENDING_PAYMENT | Webhook avec une signature invalide | 400, statut inchangé |
| T17 | US10 | Nominal | I | Commande PAID en DELIVERY | `POST /seller/orders/{id}/ship` avec un numéro de suivi | Commande SHIPPED |
| T18 | US10, RG8 | Erreur | U | Commande DELIVERED | Transition vers CANCELLED | `InvalidStateTransition`, 409 côté API |
| T19 | US13 | Nominal | I | Commande PAID | `POST /seller/orders/{id}/cancel` | Commande CANCELLED, paiement REFUNDED, stock rendu |
| T20 | NF8 | Erreur (sécurité) | I | Commande du client A | Le client B appelle `GET /orders/{id}` | 403 |
| T21 | NF8 | Erreur (sécurité) | I | Commande du vendeur A | Le vendeur B appelle `ship` | 403 |
| T22 | RG5 | Concurrence | I | Produit avec un stock de 1 | Deux `POST /orders` simultanés | Un 201 et un 422, stock jamais négatif |
| T23 | NF2 | Sécurité | U | | Inscription | Le mot de passe est stocké haché, jamais en clair |
| T24 | NF6 | RGPD | I | Client avec 2 commandes | Suppression du compte | Données personnelles anonymisées, commandes conservées |
| T25 | NF11 | Accessibilité | E2E | | Parcours d'achat complet au clavier | Toutes les étapes sont atteignables et les libellés lus par le lecteur d'écran |
| T26 | US07, RG7 | Nominal | U | 2 lignes à 20 % et 1 ligne à 5,5 % | Calcul des totaux | TVA par ligne arrondie au centime, TTC exact |
| T27 | Parcours | Nominal | E2E | Vendeur et produit publiés | Rechercher, ajouter, commander, payer, expédier, confirmer | Commande DELIVERED |

### Definition of Done

Une User Story est terminée seulement si :

- [ ] tous ses critères d'acceptation Gherkin passent ;
- [ ] ses tests unitaires et d'intégration du plan ci-dessus sont écrits et passent en intégration continue ;
- [ ] les cas d'erreur du contrat d'API sont testés (400, 401, 403, 404, 409, 422 selon la route) ;
- [ ] le code respecte le contrat OpenAPI (routes, schémas et codes de retour) ;
- [ ] la migration de base de données est écrite et rejouable, sans `synchronize` ;
- [ ] le code a été relu par un pair, via une merge request approuvée ;
- [ ] aucune régression n'apparaît sur la suite de tests existante ;
- [ ] les exigences RGPD et d'accessibilité concernées sont vérifiées ;
- [ ] la story est déployée sur l'environnement de recette et validée par le Product Owner ;
- [ ] la documentation (contrat d'API, README) est à jour.
