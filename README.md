# Journal de bord — BASICS

Ce dépôt rassemble des travaux pratiques de Python et de Data Science, organisés par thème :

- `tp1` : algorithmique, catalogue d'arômes et tests ;
- `tp2` : nettoyage et analyse avec NumPy et Pandas ;
- `tp3` : modèle relationnel et requêtes SQL ;
- `tp4` : statistiques et visualisations ;
- `tp5` : machine learning, deep learning, IA générative et séries temporelles.

## Données

Les catalogues et historiques fournis dans les exercices sont des données pédagogiques synthétiques. Ils ne représentent pas des données commerciales réelles ni les données de la base PostgreSQL `parfums`.

## Exécution

Les notebooks `.ipynb` s'ouvrent avec Jupyter. Pour lancer les tests du TP1 depuis le dossier `tp1` :

```powershell
python -m unittest discover -s tests -v
```

Les dépendances Python et les outils externes requis peuvent varier selon le notebook.
