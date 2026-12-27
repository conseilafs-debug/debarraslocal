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

## Maintenance des fiches

Les enseignes complémentaires se trouvent dans enseignes.json. Vérifier la diffusion et le statut des sièges avant actualisation. Mettre à jour les dictionnaires contacts et emails dans build.py après rapprochement des SIREN.

## Préparation AdSense

Le compte éditeur par défaut est configuré dans build.py. Une variable ADSENSE_PUBLISHER explicitement vide désactive la génération de la balise et du fichier ads.txt. Les six guides contiennent chacun un emplacement masqué en fin de contenu. Aucun script publicitaire ne se charge.

Pour changer de compte AdSense direct, vérifier la ligne fournie par Google puis définir ADSENSE_PUBLISHER au format pub- suivi de 16 chiffres dans Cloudflare Pages et reconstruire. La variable génère ads.txt et la balise de vérification sur l’accueil. Elle ne déclenche aucune diffusion.

Avant diffusion, confirmer l’approbation du site, configurer la gestion du consentement avec une CMP certifiée Google, adapter les informations de confidentialité et prévoir le retrait du consentement. Intégrer ensuite un bloc responsive identifié comme publicité dans editorial_slot avec le code du compte et tester son comportement mobile et après refus.

- [Guide ads.txt](https://support.google.com/adsense/answer/12171612?hl=fr)
- [Consentement](https://support.google.com/adsense/answer/13554116?hl=fr)
