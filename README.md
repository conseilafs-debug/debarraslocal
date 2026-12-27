# Débarras Local

Annuaire statique français construit avec Python 3.11 ou supérieur, sans dépendance.

## Cloudflare Pages

- Projet debarraslocal, branche main
- Aucun framework
- Commande de construction `python3 build.py`
- Répertoire de sortie `public`
- Racine du dépôt par défaut

Pour un autre domaine, modifier base dans build.py avant le déploiement. Utiliser un répertoire de sortie neuf à chaque construction.

## Données

Relevé du 27 décembre 2026 via [Recherche d’entreprises](https://recherche-entreprises.api.gouv.fr/search?q=debarras&etat_administratif=A&per_page=25&page=1), données Sirene Insee, Licence Ouverte 2.0. Sélection partielle par dénomination et par siège. Aucun contrôle individuel des prestations. Mise à jour manuelle de data.json par SIREN, avec dans l’ordre dénomination, commune, code postal, département et code APE. Corriger la date dans build.py lors du prochain relevé. Les demandes par courriel arrivent à Conseil.afs.
