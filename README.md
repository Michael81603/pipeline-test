# CI Pipeline Demo — Tri de Liste 🔄

Projet de démonstration d'un pipeline CI avec GitHub Actions.

## Fonctionnalités
- Tri à bulles
- Tri décroissant

## Lancer les tests localement
pip install -r requirements.txt
pytest tests/ -v

## Pipeline CI
À chaque `git push`, GitHub Actions :
1. Installe Python
2. Installe les dépendances
3. Lance tous les tests automatiquement