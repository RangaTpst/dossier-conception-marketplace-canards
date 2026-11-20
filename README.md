# Dossier de conception : Marketplace « Canards »

Dossier de conception individuel du module **Conception technique et fonctionnelle** (M1 DFS, MyDigitalSchool), sur la fonctionnalité clé **« Acheter un canard »**.

## Lire le dossier

- **Version Markdown :** [dossier_conception.md](dossier_conception.md)
- **Version PDF :** [dossier_conception.pdf](dossier_conception.pdf)
- **Documentation de l'API :** [api-doc.html](api-doc.html). GitHub affiche le code source des fichiers HTML : télécharge le fichier, puis ouvre-le dans un navigateur. Il fonctionne sans connexion.

## Contenu

| Partie | Séance | Où la trouver |
|---|---|---|
| 1. Compte-rendu d'atelier | 1 | [dossier, section 1](dossier_conception.md#1-compte-rendu-datelier) |
| 2. User Stories priorisées (INVEST, MoSCoW, Story Map, DoR) | 2 | [dossier, section 2](dossier_conception.md#2-user-stories-priorisées) |
| 3. Modèle de données (MCD, MLD, MPD, contraintes, RGPD) | 3 | [dossier, section 3](dossier_conception.md#3-modèle-de-données) |
| 4. Contrat d'API (OpenAPI 3) | 3 | [openapi_marketplace_canards.yaml](openapi_marketplace_canards.yaml), documentation lisible dans [api-doc.html](api-doc.html) |
| 5. Plan de tests et Definition of Done | 4 | [dossier, section 5](dossier_conception.md#5-plan-de-tests) |

## Arborescence

```text
.
├── dossier_conception.md            Dossier complet (source)
├── dossier_conception.pdf           Export PDF du dossier
├── openapi_marketplace_canards.yaml Contrat d'API OpenAPI 3.0.3
├── api-doc.html                     Documentation HTML du contrat d'API
├── sources/
│   ├── fiche_client.png             Fiche de besoin du client
│   └── tableau_atelier.png          Capture du tableau d'atelier
└── diagrammes/                      Schémas (source .mmd et rendu .png)
    ├── mcd                          MCD Merise
    ├── mpd                          Modèle physique PostgreSQL
    ├── activite_acheter             Diagramme d'activité UML
    └── etats_commande               Machine à états UML d'une commande
```

## Outils

- **Diagrammes :** Mermaid.js. Pour les régénérer : `npx @mermaid-js/mermaid-cli -i diagrammes/mcd.mmd -o diagrammes/mcd.png`.
- **Validation du contrat :** `npx @redocly/cli lint openapi_marketplace_canards.yaml`.
- **Régénération de la documentation de l'API :** `npx @redocly/cli build-docs openapi_marketplace_canards.yaml -o api-doc.html`.
- **Simulation de l'API :** `npx @stoplight/prism-cli mock openapi_marketplace_canards.yaml -p 4010`. L'API fictive répond sur http://localhost:4010, sans le préfixe `/api/v1`, par exemple http://localhost:4010/products.
