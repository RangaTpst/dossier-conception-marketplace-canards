# Dossier de conception : Marketplace « Canards »

Auteur : Nicolas Rouille, M1 DFS

Module : Conception technique et fonctionnelle

Formateur : Julien Demettre

Fonctionnalité clé : acheter un canard, de la recherche du produit jusqu'à sa réception.

Annexes :

- `diagrammes/` : schémas en haute résolution et leurs sources ;
- `openapi_marketplace_canards.yaml` : contrat d'API ;
- `api-doc.html` : documentation HTML du contrat.

## Sommaire

1. Compte-rendu d'atelier
2. User Stories priorisées
3. Modèle de données
4. Contrat d'API
5. Plan de tests

## 1. Compte-rendu d'atelier

### 1.1 Contexte et objectifs métier

Le client veut une marketplace multi-vendeurs spécialisée dans la vente de canards, organisée par catégories.

| Élément | Contenu |
|---|---|
| Catalogue | Canards vivants, canards en plastique, canard espion |
| Marché | France entière toute l'année, clientèle touristique étrangère |
| Objectif | Améliorer le rendement de l'entreprise |
| Supports | Site web, application mobile |
| Contraintes | Budget de 600 € négociable, mise en ligne début octobre, échéance au 10 octobre |
| Exigence | Conformité RGPD |

Format : atelier d'expression des besoins sur un tableau blanc collaboratif, utilisé à la place d'un Event Storming. Le tableau regroupe les demandes du client, leurs reformulations, les fonctionnalités qui en découlent et les questions posées. Il est découpé en deux zones, MVP et V2.

Contributeurs du tableau : Julien Demettre, Paul-Emile, Pierre Gaillard, Nicolas Rouille.

### 1.2 Tableau de l'atelier

![Tableau de l'atelier, zone MVP](sources/tableau_atelier.png)

Zone V2 :

- application mobile ;
- connexion SSO via Tinder ;
- gestion d'objets connectés pour le suivi de caméras ;
- commande multi-vendeurs et multi-pays.

### 1.3 Décisions de l'atelier

Ce tableau ne reprend que ce qui figure sur le tableau de l'atelier.

| Sujet | Demande initiale | Décision |
|---|---|---|
| Supports | Site et application mobile | Site web en MVP, application mobile en V2 |
| Paiement à plusieurs | Plusieurs personnes pour un même canard | Écarté |
| Langues | 35 langues | Français et anglais |
| Ambition | « Concurrencer Amazon », 10 M€ par mois | Être en tête des recherches locales et ciblées, améliorer le rendement |
| Catégories | Créées par les vendeurs | Gérées dans l'interface d'administration, pour éviter les doublons |
| Livraison | Toute l'Europe et le monde | Écarté, sans zone de remplacement fixée |
| Commande multi-vendeurs et multi-pays | Implicite | V2 |
| Connexion via Tinder | Demandée | V2 |
| Musique d'ambiance | Obligatoire | Optionnelle |
| Relecture du code par le neveu du client | Demandée | Écartée |

### 1.4 Registre des Hot Spots

| ID | Question | Origine | Traitement |
|---|---|---|---|
| HS1 | Jusqu'où livre-t-on ? La fiche dit « France et étranger », le tableau écarte l'Europe et le monde. | Fiche et tableau | Choix de conception CC1 |
| HS2 | Qui détient un canard vivant avant la livraison, et qui est responsable en cas de perte ? | Tableau | Choix de conception CC2 |
| HS3 | L'argent passe-t-il par la plateforme ou va-t-il directement au vendeur ? | Tableau | Choix de conception CC3 |
| HS4 | Le client refuse le bandeau de cookies, mais exige la conformité RGPD. | Tableau | Choix de conception CC4 |
| HS5 | Le budget de 600 € couvre-t-il la réalisation, ou seulement les licences et l'hébergement ? | Tableau | Question ouverte au client |
| HS6 | Quel événement fixe l'échéance du 10 octobre ? | Tableau | Question ouverte au client |
| HS7 | Les chèques-vacances sont-ils acceptables sur une marketplace ? | Fiche | Choix de conception CC6 |
| HS8 | Que désigne le « canard de 1,80 » ? | Fiche | Question ouverte au client |
| HS9 | Qu'est-ce que le « canard espion » ? | Fiche | Question ouverte au client |
| HS10 | Quels indicateurs doit afficher le tableau de bord d'administration ? | Tableau | Hors de la fonctionnalité clé |

### 1.5 Choix de conception

L'atelier n'a pas tranché les points suivants. Ces choix sont les miens : ils permettent de concevoir le MVP, et chacun est justifié.

| ID | Choix | Justification |
|---|---|---|
| CC1 | Livraison en France uniquement pour le MVP, international en Release 2. | Un seul périmètre de transporteurs, de TVA et de douane pour la première version. |
| CC2 | Les canards vivants se retirent chez le vendeur, qui en reste responsable jusqu'à la remise. | La plateforme ne transporte pas d'animaux vivants. |
| CC3 | La plateforme encaisse via un prestataire de paiement pour marketplaces, puis verse au vendeur, moins sa commission, une fois la commande livrée ou retirée. | L'acheteur est protégé tant qu'il n'a pas reçu son canard. |
| CC4 | Aucun traceur soumis à consentement dans le MVP, donc pas de bandeau. La mesure d'audience utilise un outil exempté de consentement, et le mailing marketing passe par un opt-in. | La demande du client est respectée sans enfreindre le RGPD. |
| CC5 | Une commande concerne un seul vendeur en MVP. | La commande multi-vendeurs est en V2 (décision d'atelier). Une commande correspond ainsi à un paiement et à un versement. |
| CC6 | Pas de chèques-vacances dans le MVP. | L'acceptation sur une marketplace n'est pas établie. |
| CC7 | Le stock est réservé 30 minutes à la création de la commande. | Le dernier exemplaire ne peut pas être vendu deux fois pendant un paiement. |
| CC8 | Sans confirmation, une commande expédiée est considérée comme reçue 14 jours après l'expédition. Une commande non retirée sous 14 jours est annulée et remboursée. Un colis perdu est déclaré par l'administrateur, qui déclenche le remboursement. | Aucune commande ne reste bloquée, et le vendeur finit toujours payé ou le client remboursé. |
| CC9 | Le taux de TVA est porté par la catégorie. | Il est fixé une fois par l'administrateur, et non par chaque vendeur. |
| CC10 | Les comptes inactifs depuis 3 ans sont purgés. | Durée de conservation limitée (RGPD). |

### 1.6 Dictionnaire de données

| Terme | Définition |
|---|---|
| Visiteur | Personne qui consulte le site sans être connectée. |
| Client | Visiteur authentifié qui achète des produits. |
| Vendeur | Utilisateur dont la boutique a été validée par l'administrateur et qui met des produits en vente. |
| Administrateur | Membre de l'équipe de la plateforme. Il gère les catégories, valide les boutiques, modère les produits, traite les colis perdus et suit l'activité. |
| Boutique | Espace de vente ouvert par un utilisateur. Elle doit être validée par l'administrateur avant toute publication de produit. |
| Produit | Article mis en vente par un vendeur. Sa nature est « vivant » ou « objet ». |
| Canard vivant | Produit de nature vivante, remis en main propre chez le vendeur. |
| Canard en plastique | Produit de nature objet, qui peut être expédié. |
| Catégorie | Classement des produits, défini par l'administrateur. Elle porte le taux de TVA. |
| Modération | Contrôle d'un produit par l'administrateur avant sa publication. |
| Panier | Sélection en cours d'un client. Elle contient les produits d'un seul vendeur et n'engage personne. |
| Commande | Achat d'un client auprès d'un vendeur, créé à la validation du panier. |
| Mode de remise | Livraison à une adresse en France, ou retrait chez le vendeur. |
| Paiement | Tentative de règlement d'une commande. Une commande peut en avoir plusieurs, si un paiement échoue puis est relancé. |
| Commande payée | Commande dont le paiement est confirmé par le prestataire. Le vendeur doit alors la traiter. |
| Expédition | Remise du colis au transporteur par le vendeur, avec un numéro de suivi. |
| Confirmation de réception | Action du client, ou passage automatique après 14 jours, qui clôt une commande expédiée et déclenche le versement au vendeur. |
| Commande expirée | Commande non payée dans les 30 minutes. Le stock réservé est libéré. |
| Prix de vente | Prix TTC payé pour un produit, figé dans la commande au moment de l'achat. |

### 1.7 Posture de facilitation

| Geste | Exemple dans l'atelier | Résultat |
|---|---|---|
| Recueillir la parole brute du client | Post-its bleus : « pas de bar de cookie, ça fait fuir les gens », « mon neveu vérifiera le code » | Les attentes réelles sont visibles, même celles qui ne seront pas retenues. |
| Reformuler | Post-its verts : « 35 langues » devient « FR/EN », « 10 M€ par mois » devient « améliorer le rendement » | Tout le monde emploie le même vocabulaire, et l'ambition est ramenée à un périmètre réaliste. |
| Questionner sans trancher à la place du client | Post-its violets : budget, échéance, canards vivants, flux financier | Les zones floues deviennent des Hot Spots, sans bloquer la séance. |
| Recadrer et prioriser | Post-its barrés, zones MVP et V2 | Les demandes hors périmètre sont reportées en V2, pas refusées. |

Mon rôle : j'ai posé les questions de clarification (post-its violets). Elles portent sur les points les plus risqués pour la conception : le budget face au périmètre, l'échéance, la responsabilité sur les animaux vivants et le circuit de l'argent.

Axes d'amélioration pour un prochain atelier :

- une phase d'écriture silencieuse avant la mise en commun, pour que chacun s'exprime ;
- une modélisation du parcours d'achat en Event Storming pendant l'atelier ;
- un Parking Lot affiché sur le tableau pour les questions mises de côté.

## 2. User Stories priorisées

### 2.1 Diagramme de cas d'utilisation (UML)

- **Généralisation :** Internaute est un acteur abstrait qui regroupe ce que font tous les utilisateurs du site (rechercher, consulter une fiche). Le visiteur et le client en héritent. Seul le visiteur crée un compte, et seul le client achète.
- **Vendeur :** il ouvre sa boutique et publie ses produits. Il consulte ses commandes, expédie, prépare un retrait, confirme la remise au client et peut annuler une commande payée.
- **Administrateur :** il valide les boutiques, modère les produits, gère les catégories et leur taux de TVA, déclare les colis perdus et consulte le tableau de bord. Ces actions conditionnent l'achat : sans boutique validée, produit modéré ni catégorie, il n'y a rien à acheter.
- **« include » :** passer une commande inclut toujours la vérification du stock et le paiement. Annuler une commande payée et déclarer un colis perdu incluent toujours le remboursement.
- **« extend » :** le choix d'une adresse de livraison étend la commande, seulement en cas de livraison.
- **Système externe :** le prestataire de paiement est un acteur.

![Cas d'utilisation](diagrammes/cas_utilisation.png)

### 2.2 Épine dorsale de la fonctionnalité clé

1. Mettre en vente (vendeur et administrateur)
2. Rechercher
3. Consulter la fiche
4. Constituer le panier
5. Commander et payer
6. Préparer et expédier (vendeur)
7. Recevoir

### 2.3 Backlog

Estimations en Story Points (suite de Fibonacci). Les stories Won't ne sont pas estimées.

| ID | User Story | MoSCoW | Points |
|---|---|---|---|
| US01 | En tant que visiteur, je veux rechercher un canard par mot-clé, afin de trouver rapidement le produit qui m'intéresse. | Must | 3 |
| US02 | En tant que visiteur, je veux filtrer les produits par catégorie et par nature (vivant ou objet), afin de ne voir que ce qui me correspond. | Must | 2 |
| US03 | En tant que visiteur, je veux consulter la fiche d'un produit (photos, prix TTC, vendeur, mode de remise), afin de décider de l'acheter. | Must | 2 |
| US04 | En tant que visiteur, je veux créer un compte avec mon nom et mon e-mail (téléphone facultatif), afin de commander et de suivre mes achats. | Must | 3 |
| US05 | En tant que client, je veux ajouter un produit à mon panier, afin de préparer mon achat. | Must | 3 |
| US06 | En tant que client, je veux choisir entre la livraison en France et le retrait chez le vendeur, afin de recevoir mon canard comme je le souhaite. | Must | 5 |
| US07 | En tant que client, je veux payer ma commande par carte en ligne, afin de confirmer mon achat. | Must | 8 |
| US08 | En tant que client, je veux recevoir un e-mail de confirmation de commande, afin de garder une trace de mon achat. | Should | 2 |
| US09 | En tant que vendeur, je veux voir les commandes payées de ma boutique, afin de les préparer sans délai. | Must | 2 |
| US10 | En tant que vendeur, je veux déclarer une commande expédiée (avec son numéro de suivi) ou prête au retrait, afin que le client sache où elle en est. | Must | 3 |
| US11 | En tant que client, je veux suivre le statut de mes commandes, afin de savoir quand je recevrai mon canard. | Must | 2 |
| US12 | En tant que client, je veux confirmer la réception de ma commande, afin de la clôturer et de déclencher le paiement du vendeur. | Must | 3 |
| US13 | En tant que vendeur, je veux annuler une commande payée que je ne peux pas honorer, afin que le client soit remboursé automatiquement. | Must | 5 |
| US14 | En tant que client, je veux être prévenu par e-mail de l'expédition, afin de guetter mon colis. | Should | 1 |
| US15 | En tant que client, je veux assurer mon colis pendant le transport, afin d'être couvert en cas de perte. | Should | 5 |
| US16 | En tant que visiteur, je veux partager un produit sur les réseaux sociaux, afin de le recommander à mes proches. | Could | 1 |
| US17 | En tant que client étranger, je veux me faire livrer hors de France, afin d'acheter depuis chez moi. | Should | 8 |
| US18 | En tant que client, je veux commander auprès de plusieurs vendeurs en une seule fois, afin de grouper mes achats. | Won't (V2) | |
| US19 | En tant que client, je veux payer avec des chèques-vacances, afin d'utiliser ce moyen de paiement. | Won't | |
| US20 | En tant que client, je veux me connecter avec mon compte Tinder, afin de ne pas créer de mot de passe. | Won't (V2) | |
| US21 | En tant que client, je veux payer un canard à plusieurs, afin de partager le prix avec des amis. | Won't | |
| US22 | En tant qu'administrateur, je veux déclarer un colis perdu, afin que le client soit remboursé. | Must | 2 |
| US23 | En tant qu'utilisateur, je veux ouvrir ma boutique (nom, SIRET facultatif, tarif de livraison, ville de retrait), afin de vendre mes canards sur la plateforme. | Must | 3 |
| US24 | En tant qu'administrateur, je veux valider ou refuser une boutique, afin que seuls des vendeurs vérifiés vendent sur la plateforme. | Must | 2 |
| US25 | En tant que vendeur, je veux publier un produit (titre, description, nature, catégorie, prix, stock), afin de le mettre en vente. | Must | 5 |
| US26 | En tant qu'administrateur, je veux modérer un produit avant sa publication, afin d'écarter les annonces non conformes. | Must | 3 |
| US27 | En tant qu'administrateur, je veux gérer les catégories et leur taux de TVA, afin d'éviter les doublons et d'appliquer la bonne TVA. | Must | 2 |
| US28 | En tant qu'administrateur, je veux consulter un tableau de bord des commandes, des clients et des vendeurs, afin de suivre l'activité de la plateforme. | Should | 5 |

### 2.4 Vérification INVEST des stories clés

| Critère | US05 | US06 | US07 | US10 | US13 |
|---|---|---|---|---|---|
| Indépendante | Oui, avec des produits de test | Oui, avec un panier de test | Oui, avec une commande de test | Oui, avec une commande payée de test | Oui, avec une commande payée de test |
| Négociable | Présentation libre | Présentation du choix libre | Prestataire de paiement au choix | Saisie du suivi libre | Motifs d'annulation à définir |
| Valeur | Préparer son achat | Recevoir comme on le souhaite | Achat confirmé | Client informé | Client remboursé |
| Estimable | 3 points | 5 points | 8 points | 3 points | 5 points |
| Small | Oui | Oui | Oui, webhook inclus | Oui | Oui |
| Testable | T05 à T08 | T09 à T11, T33 | T12 à T16, T31 | T17, T18, T28, T29 | T19 |

### 2.5 Règles de gestion

| ID | Règle |
|---|---|
| RG1 | Un panier, et donc une commande, ne contient que les produits d'un seul vendeur. |
| RG2 | Seuls les produits publiés et en stock peuvent être ajoutés au panier. |
| RG3 | Si le panier contient un canard vivant, le retrait chez le vendeur est obligatoire. |
| RG4 | Une livraison exige une adresse complète en France, appartenant au client. |
| RG5 | Le stock est réservé à la création de la commande, puis libéré si la commande expire (30 minutes) ou est annulée. |
| RG6 | Le résultat d'un paiement n'est pris en compte qu'une seule fois, et seulement si sa signature est valide. |
| RG7 | Le total TTC est la somme des lignes (quantité x prix de vente TTC) plus les frais de livraison. La TVA d'une ligne vaut TTC x taux / (1 + taux), arrondie au centime. |
| RG8 | Le statut d'une commande ne change que selon la machine à états (section 3.6). Toute autre transition est refusée. |
| RG9 | Le prix de vente et le taux de TVA sont figés dans la commande au moment de l'achat. |
| RG10 | Une commande expédiée passe à Livrée à la confirmation du client, ou automatiquement 14 jours après l'expédition. |
| RG11 | Une commande prête au retrait et non retirée sous 14 jours est annulée, remboursée, et son stock est rendu. |
| RG12 | Un colis déclaré perdu par l'administrateur entraîne l'annulation et le remboursement de la commande. |
| RG13 | Une création de commande rejouée avec la même clé d'idempotence ne crée pas de seconde commande. |
| RG14 | Seul un vendeur dont la boutique est validée peut publier un produit. Un produit publié attend la modération avant d'être visible. |

### 2.6 Scénarios Gherkin de la story la plus complexe : US07

```gherkin
# language: fr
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

### 2.7 Diagramme d'activité UML : commander et payer

Le diagramme est découpé en quatre couloirs (Client, Système, Prestataire de paiement, Vendeur). Les losanges vides sont des nœuds de décision ou de fusion, et les conditions se lisent sur les gardes entre crochets. Les étapes d'erreur sont en rouge.

![Diagramme d'activité](diagrammes/activite_acheter.png)

### 2.8 Story Map

| Épine dorsale | Mettre en vente | Rechercher | Consulter | Panier | Commander et payer | Préparer et expédier | Recevoir |
|---|---|---|---|---|---|---|---|
| Release 1 (MVP) : Must | US23 Boutique<br>US24 Validation<br>US27 Catégories<br>US25 Publication<br>US26 Modération | US01 Recherche<br>US02 Filtres | US03 Fiche produit | US04 Compte<br>US05 Ajout au panier | US06 Mode de remise<br>US07 Paiement CB | US09 Commandes reçues<br>US10 Expédition ou retrait<br>US13 Annulation et remboursement | US11 Suivi<br>US12 Confirmation de réception<br>US22 Colis perdu |
| Release 2 : Should | | | | | US08 E-mail de confirmation<br>US17 International | US15 Assurance | US14 E-mail d'expédition |
| Plus tard : Could | | | US16 Partage social | | | | |

Hors parcours d'achat : US28 tableau de bord d'administration (Should, Release 2). Ses indicateurs restent à définir avec le client (HS10).

Won't : US18 multi-vendeurs (V2), US19 chèques-vacances, US20 connexion Tinder (V2), US21 paiement à plusieurs.

Le MVP couvre tout le parcours, de la mise en vente à la réception, avec les seules stories sans lesquelles on ne peut pas vendre, ou pas légalement (paiement, remboursement). Il compte 18 stories et 58 points. Les autres stories ont une solution de repli : le statut de la commande reste visible dans le compte client, et la livraison se limite à la France.

### 2.9 Definition of Ready

Une User Story entre en sprint quand :

- elle suit le format « En tant que, je veux, afin de », avec un rôle précis ;
- elle respecte les 6 critères INVEST ;
- ses critères d'acceptation sont écrits en Gherkin, avec le cas nominal, au moins un cas d'erreur et les cas alternatifs ;
- ses règles de gestion sont référencées (RGx) ;
- son parcours est décrit (diagramme d'activité ou de cas d'utilisation) ;
- son impact sur le modèle de données est identifié (tables et colonnes) ;
- les routes d'API concernées existent dans le contrat OpenAPI ;
- ses dépendances avec d'autres stories sont levées ;
- l'équipe l'a estimée en Story Points.

## 3. Modèle de données

Conventions de nommage :

- les entités sont au pluriel et les associations sont nommées par un verbe conjugué au présent, comme dans le modèle du cours ;
- chaque propriété porte un nom unique dans le MCD (par exemple `nom_utilisateur`, `nom_categorie`, `statut_commande`, `statut_paiement`), et chaque identifiant est nommé `id_<entité>` ;
- dans le MLD, l'identifiant est souligné et les clés étrangères sont préfixées par `#`.

### 3.1 MCD (Merise)

![MCD](diagrammes/mcd.png)

En Merise, la cardinalité s'écrit du côté de l'entité qu'elle décrit.

| Association | Côté 1 | Côté 2 | Type | Lecture |
|---|---|---|---|---|
| Gèrent | Utilisateurs (0,1) | Vendeurs (1,1) | 1:1 | Un utilisateur gère au plus une boutique, et une boutique est gérée par un seul utilisateur. |
| Proposent | Vendeurs (0,n) | Produits (1,1) | 1:N | Un vendeur propose 0 à n produits, et un produit appartient à un seul vendeur. |
| Classent | Categories (0,n) | Produits (1,1) | 1:N | Une catégorie classe 0 à n produits, et un produit a une seule catégorie. |
| Possèdent | Utilisateurs (0,1) | Paniers (1,1) | 1:1 | Un utilisateur possède au plus un panier, et un panier appartient à un seul utilisateur. |
| Contiennent | Paniers (0,n) | Produits (0,n) | N:N | Un panier contient 0 à n produits, et un produit figure dans 0 à n paniers. Porte `quantite_panier`. |
| Enregistrent | Utilisateurs (0,n) | Adresses (1,1) | 1:N | Un utilisateur enregistre 0 à n adresses, et une adresse appartient à un seul utilisateur. |
| Passent | Utilisateurs (0,n) | Commandes (1,1) | 1:N | Un utilisateur passe 0 à n commandes, et une commande a un seul client. |
| Desservent | Adresses (0,n) | Commandes (0,1) | 1:N | Une commande est livrée à une adresse au plus, et à aucune en cas de retrait. |
| Comportent | Commandes (1,n) | Produits (0,n) | N:N | Une commande comporte au moins un produit, et un produit figure dans 0 à n commandes. Porte `quantite_commandee`, `prix_vente_ttc` et `taux_tva_applique`. |
| Règlent | Commandes (0,n) | Paiements (1,1) | 1:N | Une commande a 0 à n tentatives de paiement, et un paiement règle une seule commande. |

Le MCD ne contient aucune donnée calculable. Les totaux d'une commande se calculent à partir de ses lignes (RG7).

Le MCD ne contient pas non plus d'association déductible. Le vendeur d'une commande se déduit des produits qu'elle comporte, puisqu'ils appartiennent tous au même vendeur (RG1).

Le prix de vente et le taux appliqué ne sont pas des doublons de `prix_ttc` et de `taux_tva`. Ce sont les valeurs figées au moment de l'achat (RG9).

Contraintes que les cardinalités ne peuvent pas exprimer :

- CI1 : tous les produits associés à une commande par Comportent sont proposés par le même vendeur (RG1). Il en va de même pour les produits d'un panier ;
- CI2 : l'adresse liée à une commande par Desservent appartient à l'utilisateur qui passe cette commande (RG4).

### 3.2 MLD textuel

- **utilisateurs** (<u>id_utilisateur</u>, nom_utilisateur, email, telephone, mot_de_passe, role, compte_actif, date_inscription)
- **vendeurs** (<u>id_vendeur</u>, nom_boutique, siret, statut_vendeur, tarif_livraison, ville_retrait, date_creation_boutique, #id_utilisateur)
- **categories** (<u>id_categorie</u>, nom_categorie, taux_tva)
- **produits** (<u>id_produit</u>, titre, description, nature, prix_ttc, stock, statut_moderation, date_publication, #id_vendeur, #id_categorie)
- **paniers** (<u>id_panier</u>, date_maj_panier, #id_utilisateur)
- **lignes_panier** (<u>#id_panier</u>, <u>#id_produit</u>, quantite_panier)
- **adresses** (<u>id_adresse</u>, destinataire, ligne1, ligne2, code_postal, ville, pays, archivee, #id_utilisateur)
- **commandes** (<u>id_commande</u>, numero_commande, statut_commande, mode_remise, frais_livraison, transporteur, numero_suivi, date_commande, date_expiration, #id_utilisateur, #id_adresse)
- **lignes_commande** (<u>#id_commande</u>, <u>#id_produit</u>, quantite_commandee, prix_vente_ttc, taux_tva_applique)
- **paiements** (<u>id_paiement</u>, montant_paiement, statut_paiement, reference_paiement, date_paiement, #id_commande)

Passage du MCD au MLD :

- association 1:N : la clé étrangère va du côté (1,1). Du côté (0,1), comme pour `#id_adresse`, elle peut être nulle ;
- association 1:1 : clé étrangère avec contrainte d'unicité (`vendeurs.id_utilisateur`, `paniers.id_utilisateur`) ;
- association N:N : elle devient une table dont la clé primaire réunit les deux clés étrangères et qui reçoit les propriétés de l'association (`lignes_panier`, `lignes_commande`) ;
- les 8 entités et les 2 associations N:N donnent 10 tables.

### 3.3 MPD (PostgreSQL)

Mermaid n'accepte pas les parenthèses dans les types : `VARCHAR_150` correspond à `VARCHAR(150)` et `DECIMAL_10_2` à `DECIMAL(10,2)`. Les liens suivent la notation en pattes de corbeau : le symbole se place du côté de l'entité qu'il compte.

Un trait plein marque une relation identifiante : la clé étrangère fait partie de la clé primaire, comme dans `lignes_panier` et `lignes_commande`. Les pointillés marquent une relation non identifiante.

![MPD](diagrammes/mpd.png)

Le MPD ajoute au MLD trois dénormalisations et une colonne technique :

| Colonne | Raison | Garantie |
|---|---|---|
| `commandes.id_vendeur` | Lister les commandes d'un vendeur (US09) sans parcourir les lignes | Égale au vendeur des produits de la commande (CI1), fixée à la création |
| `commandes.total_tva`, `commandes.total_ttc` | Contrôler le montant payé et afficher les commandes sans recalcul | Calculés selon RG7 à la création, puis jamais modifiés |
| `commandes.cle_idempotence` | Empêcher une seconde commande lors d'une requête rejouée (RG13) | Contrainte d'unicité |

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
| utilisateurs | `email` unique et non nul, `role` parmi CLIENT, VENDEUR ou ADMIN, `telephone` facultatif, `mot_de_passe` stocké haché (bcrypt) |
| vendeurs | `id_utilisateur` unique, `statut_vendeur` parmi PENDING, APPROVED, REJECTED ou SUSPENDED, `tarif_livraison >= 0`, `siret` de 14 chiffres s'il est renseigné |
| categories | `nom_categorie` unique, `0 <= taux_tva < 1` |
| produits | `prix_ttc > 0`, `stock >= 0`, `nature` parmi LIVE ou OBJECT, `statut_moderation` parmi PENDING_REVIEW, PUBLISHED ou REJECTED |
| paniers | `id_utilisateur` unique |
| lignes_panier | clé primaire (`id_panier`, `id_produit`), `quantite_panier` entre 1 et 20, produits d'un seul vendeur (CI1) |
| adresses | `code_postal` de 5 chiffres, `pays = 'FR'` en MVP (RG4). Une adresse utilisée par une commande est archivée, jamais supprimée. |
| commandes | `numero_commande` unique, `cle_idempotence` unique, `statut_commande` conforme à la machine à états (RG8), `mode_remise` parmi DELIVERY ou PICKUP, `id_adresse` non nul si DELIVERY et appartenant au client (CI2) |
| lignes_commande | clé primaire (`id_commande`, `id_produit`), `quantite_commandee >= 1`, `prix_vente_ttc` et `taux_tva_applique` figés à la commande (RG9) |
| paiements | `reference_paiement` unique (RG6), `montant_paiement > 0`, `statut_paiement` parmi PENDING, SUCCEEDED, FAILED ou REFUNDED |

Suppressions : les clés étrangères sont en `ON DELETE RESTRICT`. Un produit ou un utilisateur présent dans une commande n'est jamais supprimé : il est désactivé ou anonymisé.

Concurrence : la réservation du stock (RG5) se fait dans une transaction, avec un verrou pessimiste sur les lignes `produits` concernées. Deux clients ne peuvent donc pas acheter le dernier exemplaire en même temps.

### 3.6 Machine à états d'une commande (UML)

Les transitions suivent la syntaxe UML `événement [garde] / effet`. `after(durée)` désigne un événement temporel.

![Machine à états](diagrammes/etats_commande.png)

| État de départ | Transition | État d'arrivée |
|---|---|---|
| (initial) | créerCommande / réserver le stock | PENDING_PAYMENT |
| PENDING_PAYMENT | paiementConfirmé | PAID |
| PENDING_PAYMENT | after(30 min) / libérer le stock | EXPIRED |
| PENDING_PAYMENT | annulerParClient / libérer le stock | CANCELLED |
| PAID | expédier [mode = DELIVERY] | SHIPPED |
| PAID | préparer [mode = PICKUP] | READY_FOR_PICKUP |
| PAID | annulerParVendeur / rembourser, remettre en stock | CANCELLED |
| SHIPPED | confirmerRéception, after(14 j) / verser au vendeur | DELIVERED |
| SHIPPED | déclarerPerte / rembourser | CANCELLED |
| READY_FOR_PICKUP | confirmerRemise / verser au vendeur | COLLECTED |
| READY_FOR_PICKUP | after(14 j) / rembourser, remettre en stock | CANCELLED |

DELIVERED, COLLECTED, CANCELLED et EXPIRED sont des états finaux.

### 3.7 Exigences non fonctionnelles

#### RGPD

| ID | Exigence | Vérification |
|---|---|---|
| NF1 | Minimisation : seuls le nom, l'e-mail, l'adresse (en cas de livraison) et le téléphone (facultatif) sont collectés. | Revue du modèle (3.2) |
| NF2 | Les mots de passe sont hachés avec bcrypt et limités à 72 octets. | Revue de code, test T23 |
| NF3 | Tous les échanges passent en HTTPS. | Scan de configuration |
| NF4 | Aucune donnée bancaire n'est stockée ni journalisée : le prestataire de paiement les traite. | Revue du modèle et des journaux |
| NF5 | Aucun traceur soumis à consentement en MVP (CC4). | Audit des cookies |
| NF6 | Droit à l'effacement : le compte est anonymisé (nom, e-mail, téléphone, adresses) et les commandes sont conservées pour la comptabilité. | Test T24 |
| NF7 | Les comptes inactifs depuis 3 ans sont purgés (CC10). Les pièces comptables sont conservées 10 ans. | Tâche planifiée testée |
| NF8 | Un client ne voit que ses commandes et ses adresses, un vendeur que les commandes de sa boutique, et seules les routes d'administration exigent le rôle ADMIN. | Tests T20, T21, T32, T33, T36 |

#### Performance et accessibilité

| ID | Exigence | Vérification |
|---|---|---|
| NF9 | La recherche de produits répond en moins de 300 ms en moyenne pour 50 requêtes par seconde. | Test de charge |
| NF10 | Le site supporte 1 000 utilisateurs connectés en même temps sans erreur serveur. | Test de montée en charge |
| NF11 | Le parcours d'achat respecte le niveau AA du RGAA : contraste d'au moins 4,5:1, libellés et `aria-label`, navigation complète au clavier. | Audit d'accessibilité, test T25 |

## 4. Contrat d'API

Le contrat est dans [openapi_marketplace_canards.yaml](openapi_marketplace_canards.yaml) (OpenAPI 3.0.3, 29 opérations). Il passe la validation Redocly CLI sans erreur, et sa documentation HTML est dans [api-doc.html](api-doc.html).

| Méthode et route | Rôle requis | Usage | US | Codes d'erreur |
|---|---|---|---|---|
| `GET /categories` | Aucun | Lister les catégories | US02 | |
| `GET /products` | Aucun | Rechercher et filtrer | US01, US02 | 400 |
| `GET /products/{productId}` | Aucun | Fiche produit | US03 | 404 |
| `POST /auth/register` | Aucun | Créer un compte | US04 | 400, 409 |
| `POST /auth/login` | Aucun | Se connecter | US04 | 400, 401 |
| `GET /me/addresses` | CLIENT | Lister ses adresses | US06 | 401 |
| `POST /me/addresses` | CLIENT | Enregistrer une adresse | US06 | 400 (dont hors France), 401 |
| `DELETE /me/addresses/{addressId}` | CLIENT | Supprimer ou archiver une adresse | US06 | 401, 404 |
| `GET /cart` | CLIENT | Consulter son panier | US05 | 401 |
| `POST /cart/items` | CLIENT | Ajouter au panier | US05 | 400, 401, 404, 409 (autre vendeur), 422 (stock) |
| `DELETE /cart/items/{productId}` | CLIENT | Retirer du panier | US05 | 401, 404 |
| `POST /orders` | CLIENT | Créer la commande et obtenir l'URL de paiement | US06, US07 | 400, 401, 404 (adresse), 409 (panier vide, clé réutilisée), 422 (stock, canard vivant) |
| `GET /orders` | CLIENT | Mes commandes | US11 | 401 |
| `GET /orders/{orderId}` | CLIENT propriétaire | Détail d'une commande | US11 | 401, 403, 404 |
| `POST /orders/{orderId}/cancel` | CLIENT propriétaire | Annuler avant le paiement | | 401, 403, 404, 409 |
| `POST /orders/{orderId}/confirm-receipt` | CLIENT propriétaire | Confirmer la réception | US12 | 401, 403, 404, 409 |
| `POST /webhooks/payments` | Signature du prestataire | Résultat du paiement | US07 | 400 |
| `GET /seller/orders` | VENDEUR | Commandes de sa boutique | US09 | 401, 403 |
| `POST /seller/orders/{orderId}/ship` | VENDEUR de la commande | Déclarer l'expédition | US10 | 400, 401, 403, 404, 409 |
| `POST /seller/orders/{orderId}/ready-for-pickup` | VENDEUR de la commande | Déclarer prête au retrait | US10 | 401, 403, 404, 409 |
| `POST /seller/orders/{orderId}/collected` | VENDEUR de la commande | Confirmer la remise | US10 | 401, 403, 404, 409 |
| `POST /seller/orders/{orderId}/cancel` | VENDEUR de la commande | Annuler et rembourser | US13 | 400, 401, 403, 404, 409 |
| `POST /admin/orders/{orderId}/declare-lost` | ADMIN | Déclarer un colis perdu | US22 | 401, 403, 404, 409 |
| `POST /seller/shop` | CLIENT | Ouvrir sa boutique | US23 | 400, 401, 409 (boutique existante) |
| `POST /seller/products` | VENDEUR à boutique validée | Publier un produit | US25 | 400, 401, 403 (boutique non validée), 404 (catégorie) |
| `POST /admin/sellers/{sellerId}/review` | ADMIN | Valider ou refuser une boutique | US24 | 400, 401, 403, 404, 409 |
| `POST /admin/products/{productId}/review` | ADMIN | Publier ou refuser un produit | US26 | 400, 401, 403, 404, 409 |
| `POST /admin/categories` | ADMIN | Créer une catégorie | US27 | 400, 401, 403, 409 (nom existant) |
| `PUT /admin/categories/{categoryId}` | ADMIN | Modifier une catégorie et son taux de TVA | US27 | 400, 401, 403, 404, 409 |

Conventions :

- les erreurs suivent la RFC 9457 (`application/problem+json`), avec un champ `code` pour l'erreur métier ;
- les montants sont des chaînes décimales en euros TTC (`"24.90"`), calculées par le serveur, pour éviter les erreurs d'arrondi des nombres flottants ;
- `POST /orders` exige un en-tête `Idempotency-Key` (RG13) ;
- 409 signale une transition refusée par la machine à états (RG8), et 403 l'accès à la ressource d'un autre utilisateur ou un rôle insuffisant ;
- les transitions automatiques (expiration, confirmation après 14 jours, retrait non effectué) sont exécutées par une tâche planifiée du serveur et n'ont pas de route ;
- le tableau de bord (US28) est prévu en Release 2 : ses routes seront ajoutées quand ses indicateurs seront définis (HS10).

## 5. Plan de tests

Niveaux :

- U (unitaire) : domaine et règles métier ;
- I (intégration) : API et base de données ;
- E2E (de bout en bout) : parcours dans le navigateur.

| ID | Exigence | Type | Niveau | Préconditions | Action | Résultat attendu |
|---|---|---|---|---|---|---|
| T01 | US01 | Nominal | I | 3 produits publiés, dont 1 contenant « jaune » | `GET /products?q=jaune` | 200, 1 résultat |
| T02 | US01, RG2 | Erreur | I | 1 produit en attente de modération | Recherche de ce produit | Le produit n'apparaît pas |
| T03 | US02 | Alternatif | I | Produits vivants et objets | `GET /products?nature=LIVE` | Seuls les canards vivants |
| T04 | US03 | Erreur | I | | `GET /products/{id inconnu}` | 404 |
| T05 | US05 | Nominal | I | Client connecté, produit en stock | `POST /cart/items` (quantité 2) | 201, total égal à 2 fois le prix TTC |
| T06 | US05, RG1 | Erreur | I | Panier contenant un produit du vendeur A | Ajout d'un produit du vendeur B | 409 `CART_SINGLE_SELLER` |
| T07 | US05 | Erreur | I | Client connecté | Ajout avec une quantité de 0 | 400 |
| T08 | US05, RG2 | Erreur | I | Produit avec un stock de 1 | Ajout avec une quantité de 3 | 422 `INSUFFICIENT_STOCK` |
| T09 | US06 | Nominal | I | Panier d'objets, adresse en France enregistrée | `POST /orders` en DELIVERY avec cette adresse | 201, statut PENDING_PAYMENT, frais de livraison inclus |
| T10 | US06, RG3 | Erreur | I | Panier contenant un canard vivant | `POST /orders` en DELIVERY | 422 `LIVE_DUCK_PICKUP_ONLY` |
| T11 | US06, RG4 | Erreur | I | Client connecté | `POST /me/addresses` avec une adresse en Belgique | 400 |
| T12 | US07 | Nominal | I | Commande PENDING_PAYMENT | Webhook « paiement réussi » signé | Commande PAID, stock décompté |
| T13 | US07 | Alternatif | I | Commande PENDING_PAYMENT | Webhook « paiement refusé » | Statut inchangé, nouvel essai possible |
| T14 | US07, RG5 | Erreur | U | Commande créée il y a 30 minutes | Tâche d'expiration | Commande EXPIRED, stock libéré |
| T15 | US07, RG6 | Cas limite | I | Commande PAID | Même webhook rejoué | Aucun nouveau paiement, statut inchangé |
| T16 | US07, RG6 | Erreur | I | Commande PENDING_PAYMENT | Webhook avec une signature invalide | 400, statut inchangé |
| T17 | US10 | Nominal | I | Commande PAID en DELIVERY | `POST /seller/orders/{id}/ship` avec un numéro de suivi | Commande SHIPPED |
| T18 | US10, RG8 | Erreur | U | Commande DELIVERED | Transition vers CANCELLED | Exception de transition, 409 côté API |
| T19 | US13 | Nominal | I | Commande PAID | `POST /seller/orders/{id}/cancel` | Commande CANCELLED, paiement REFUNDED, stock rendu |
| T20 | NF8 | Sécurité | I | Commande du client A | Le client B appelle `GET /orders/{id}` | 403 |
| T21 | NF8 | Sécurité | I | Commande du vendeur A | Le vendeur B appelle `ship` | 403 |
| T22 | RG5 | Concurrence | I | Produit avec un stock de 1 | Deux `POST /orders` simultanés | Un 201 et un 422, stock jamais négatif |
| T23 | NF2 | Sécurité | U | | Inscription | Mot de passe stocké haché, jamais en clair |
| T24 | NF6 | RGPD | I | Client avec 2 commandes | Suppression du compte | Données personnelles anonymisées, commandes conservées |
| T25 | NF11 | Accessibilité | E2E | | Parcours d'achat complet au clavier | Toutes les étapes accessibles, libellés lus par le lecteur d'écran |
| T26 | US07, RG7 | Nominal | U | 2 lignes d'une catégorie à taux A et 1 ligne d'une catégorie à taux B | Calcul des totaux | TVA de chaque ligne arrondie au centime, total TTC exact |
| T27 | Parcours | Nominal | E2E | Vendeur et produit publiés | Rechercher, ajouter, commander, payer, expédier, confirmer | Commande DELIVERED |
| T28 | US12, RG10 | Alternatif | U | Commande SHIPPED depuis 14 jours, sans confirmation | Tâche planifiée | Commande DELIVERED, versement au vendeur |
| T29 | US10, RG11 | Erreur | U | Commande READY_FOR_PICKUP depuis 14 jours | Tâche planifiée | Commande CANCELLED, remboursement, stock rendu |
| T30 | US22, RG12 | Erreur | I | Commande SHIPPED | `POST /admin/orders/{id}/declare-lost` | Commande CANCELLED, paiement REFUNDED |
| T31 | US07, RG13 | Cas limite | I | Panier valide | Deux `POST /orders` avec la même `Idempotency-Key` | Une seule commande, la seconde réponse renvoie la même (200) |
| T32 | NF8 | Sécurité | I | Client connecté | `GET /seller/orders` | 403 |
| T33 | US06, RG4 | Sécurité | I | Adresse appartenant au client B | Le client A appelle `POST /orders` avec cette adresse | 404 |
| T34 | US23 | Nominal | I | Client connecté sans boutique | `POST /seller/shop` | 201, boutique au statut PENDING |
| T35 | US23 | Erreur | I | Client possédant déjà une boutique | `POST /seller/shop` | 409 |
| T36 | US24, NF8 | Sécurité | I | Client connecté | `POST /admin/sellers/{id}/review` | 403 |
| T37 | US25, RG14 | Erreur | I | Vendeur dont la boutique est PENDING | `POST /seller/products` | 403 |
| T38 | US25, RG14 | Nominal | I | Vendeur dont la boutique est APPROVED | `POST /seller/products` | 201, produit PENDING_REVIEW, absent de la recherche |
| T39 | US26, RG2 | Nominal | I | Produit PENDING_REVIEW | L'administrateur le publie | Produit PUBLISHED, visible dans la recherche |
| T40 | US27 | Erreur | I | Catégorie « Canards vivants » existante | `POST /admin/categories` avec le même nom | 409 |

### Definition of Done

Une User Story est terminée quand :

- tous ses critères d'acceptation Gherkin passent ;
- ses tests unitaires et d'intégration sont écrits et passent en intégration continue ;
- les cas d'erreur du contrat d'API sont testés (400, 401, 403, 404, 409, 422 selon la route) ;
- le code respecte le contrat OpenAPI (routes, schémas, codes de retour) ;
- la migration de base de données est écrite et rejouable ;
- le code a été relu et approuvé par un pair ;
- aucun test existant n'est cassé ;
- les exigences RGPD et d'accessibilité concernées sont vérifiées ;
- la story est déployée en recette et validée par le Product Owner ;
- la documentation (contrat d'API, README) est à jour.

---

<sub>Document structuré avec l'aide de l'IA.</sub>
