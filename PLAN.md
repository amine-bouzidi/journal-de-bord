***TP 1 — Algorithmique, Python et Jupyter Notebook***

Fondamentaux 01

Objectif : développer ta capacité à résoudre un problème métier avec Python.



Travaux à réaliser :

\- Créer un catalogue d'arômes alimentaires.

\- Développer des fonctions de recherche par nom, famille et application.

\- Utiliser les conditions, boucles, fonctions et structures de données.

\- Gérer les erreurs et les données manquantes.

\- Organiser le code en fonctions réutilisables.

\- Documenter les traitements dans un Notebook Jupyter.

Livrables :

\- Un Notebook 01\_python\_algorithmique.ipynb.

\- Un script Python réutilisable.

\- Des tests de fonctionnement.



***TP 2 — Manipulation des données avec NumPy et Pandas***

Fondamentaux 02

Objectif : savoir préparer, nettoyer et transformer un jeu de données.



Travaux à réaliser :

\- Importer un fichier CSV contenant le catalogue.

\- Examiner sa structure et ses types de données.

\- Détecter les doublons et valeurs manquantes.

\- Normaliser les noms de familles.

\- Transformer les colonnes et créer de nouvelles variables.

\- Utiliser NumPy pour les calculs numériques.

\- Réaliser des agrégations et des regroupements avec Pandas.

Exemples de questions métier :

\- Quelle famille contient le plus d'arômes ?

\- Quels arômes sont compatibles avec les applications de boulangerie ?

\- Quel est le délai moyen d'approvisionnement ?

\- Quels arômes présentent une bonne stabilité thermique ?

Livrable : 02\_data\_cleaning\_analysis.ipynb, accompagné d'un jeu de données propre.



***TP 3 — Bases de données et SQL***

Fondamentaux 03

Objectif : apprendre à structurer et interroger des données métier.



Travaux à réaliser :

\- Concevoir un modèle relationnel.

\- Créer les tables et leurs relations.

\- Définir les clés primaires et étrangères.

\- Insérer les données du catalogue.

\- Écrire des requêtes SQL avec SELECT, WHERE, GROUP BY, JOIN, HAVING.

\- Comparer certaines analyses SQL avec les résultats obtenus sous Pandas.

Exemples de requêtes :

\- Identifier les arômes par famille.

\- Comparer les prix indicatifs.

\- Rechercher les arômes ayant un délai inférieur à un certain seuil.

\- Identifier les applications les plus représentées.

Livrable : 03\_database\_sql.sql, avec le schéma relationnel et les requêtes documentées.





***TP 4 — Statistiques et visualisation des données***

Fondamentaux 04

Objectif : transformer les données en informations compréhensibles et exploitables.



Travaux à réaliser :

\- Calculer moyenne, médiane, variance et écart-type.

\- Étudier la distribution des prix.

\- Analyser les délais d'approvisionnement.

\- Comparer les familles d'arômes.

\- Identifier les éventuelles valeurs atypiques.

\- Construire des visualisations avec Matplotlib et Seaborn.

Livrable : 04\_statistiques\_visualisation.ipynb, avec un tableau de bord analytique ou une série de graphiques commentés.



***TP 5 — Machine Learning, Deep Learning et IA générative***

L'objectif est de réaliser trois expérimentations indépendantes sur le même jeu de données.



A. Machine Learning — Analyse prédictive

Projet : prédiction des caractéristiques commerciales des arômes.

\- Étudier les variables disponibles.

\- Construire un modèle de régression pour prédire le prix indicatif.

\- Tester un modèle de classification pour prédire la stabilité thermique, si la variable est exploitable.

\- Comparer plusieurs algorithmes : Linear Regression, Random Forest, Decision Tree.

\- Évaluer les modèles avec MAE, RMSE, R² et F1-score selon le problème.

\- Interpréter les résultats et identifier les variables importantes.



B. Deep Learning — Réseau de neurones

Projet : prédiction du délai d'approvisionnement.

\- Construire un réseau de neurones avec TensorFlow/Keras.

\- Préparer et normaliser les données.

\- Définir les couches du réseau.

\- Entraîner le modèle.

\- Étudier les fonctions de perte et les optimisateurs.

\- Comparer les résultats avec le modèle classique de Machine Learning.

L'objectif est de comprendre concrètement les différences entre Machine Learning traditionnel et Deep Learning.



C. IA générative — Expérimentation indépendante

Projet : génération automatique de fiches techniques d'arômes.

\- Utiliser un modèle d'IA générative existant.

\- Construire des prompts structurés.

\- Générer des fiches descriptives à partir des caractéristiques des données.

\- Imposer un format de sortie JSON.

\- Tester différents prompts.

\- Évaluer la cohérence, la précision et la fidélité des informations générées.

\- Identifier les hallucinations et les informations inventées.

Ici, pas de RAG, pas de ChromaDB, pas de moteur de recherche sémantique et pas de chatbot Givaudan.

