# Marketplace Canards : dossier de conception

Dossier de conception de la fonctionnalité « Acheter un canard » d'une marketplace multi-vendeurs de canards.

Module Conception technique et fonctionnelle, M1 DFS, MyDigitalSchool.

## Contenu

| Partie | Fichier |
|---|---|
| 1. Compte-rendu d'atelier | [dossier_conception.md, section 1](dossier_conception.md#1-compte-rendu-datelier) |
| 2. User Stories priorisées (cas d'utilisation, INVEST, MoSCoW, Story Map, DoR) | [dossier_conception.md, section 2](dossier_conception.md#2-user-stories-priorisées) |
| 3. Modèle de données (MCD, MLD, MPD, contraintes, RGPD) | [dossier_conception.md, section 3](dossier_conception.md#3-modèle-de-données) |
| 4. Contrat d'API (OpenAPI 3.0.3) | [openapi_marketplace_canards.yaml](openapi_marketplace_canards.yaml) |
| 5. Plan de tests de recette et Definition of Done | [dossier_conception.md, section 5](dossier_conception.md#5-plan-de-tests) |
| Décisions d'architecture (ADR) | [adr/](adr/) |

Le dossier complet existe aussi en PDF : [dossier_conception.pdf](dossier_conception.pdf).

## Arborescence

```text
.
├── dossier_conception.md            Dossier de conception
├── dossier_conception.pdf           Export PDF du dossier
├── openapi_marketplace_canards.yaml Contrat d'API
├── api-doc.html                     Documentation HTML du contrat d'API
├── adr/                             Décisions d'architecture (format MADR)
├── diagrammes/                      Sources (.mmd, .py) et rendus (.png)
│   ├── cas_utilisation              Diagramme de cas d'utilisation UML
│   ├── activite_acheter             Diagramme d'activité UML
│   ├── etats_commande               Machine à états UML d'une commande
│   ├── mcd                          MCD
│   └── mpd                          Modèle physique PostgreSQL
└── sources/
    ├── fiche_client.png             Fiche de besoin du client
    └── tableau_atelier.png          Tableau de l'atelier
```

## Prérequis

- Node.js 18 ou plus récent. Les outils s'exécutent avec `npx`, sans installation globale.
- Python 3 avec PyMuPDF (`pip install pymupdf`), uniquement pour régénérer le diagramme de cas d'utilisation.

## Documentation de l'API

Ouvrir `api-doc.html` dans un navigateur. GitHub affiche le source des fichiers HTML : le fichier doit être téléchargé ou le dépôt cloné.

Régénérer la documentation après une modification du contrat :

```bash
npx @redocly/cli build-docs openapi_marketplace_canards.yaml -o api-doc.html
```

## Validation du contrat

```bash
npx @redocly/cli lint openapi_marketplace_canards.yaml
```

## API simulée

Démarrer un serveur fictif qui répond selon le contrat :

```bash
npx @stoplight/prism-cli mock openapi_marketplace_canards.yaml -p 4010
```

Le serveur écoute sur http://localhost:4010. Les routes s'appellent sans le préfixe `/api/v1`, par exemple :

```bash
curl http://localhost:4010/products
```

Les routes protégées attendent un en-tête `Authorization: Bearer <jeton>`. Les erreurs sont renvoyées au format `application/problem+json` (RFC 9457).

## Diagrammes

Régénérer un diagramme Mermaid après modification de sa source :

```bash
npx @mermaid-js/mermaid-cli -i diagrammes/mcd.mmd -o diagrammes/mcd.png -b white -s 2
```

Régénérer le diagramme de cas d'utilisation :

```bash
python diagrammes/cas_utilisation.py
```

---

<sub>Dossier structuré avec l'aide de l'IA.</sub>
