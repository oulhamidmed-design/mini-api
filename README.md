# mini-api

![CI](https://github.com/oulhamidmed-design/mini-api/actions/workflows/ci.yml/badge.svg)

Une mini API Python (FastAPI) qui expose de petits outils : maths, texte, conversions et validations. Projet noté du module Git et GitHub.

## Installation

```bash
git clone https://github.com/oulhamidmed-design/mini-api.git
cd mini-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Lancement

### En local

```bash
uvicorn app.main:app --reload
```

L'API écoute sur http://localhost:8000. La documentation interactive est sur http://localhost:8000/docs.

### Avec Docker

```bash
docker build -t mini-api .
docker run -p 8000:8000 mini-api
```

Ou avec l'image publiée sur ghcr.io (après le tag `v1.0.0`) :

```bash
docker run -p 8000:8000 ghcr.io/oulhamidmed-design/mini-api:v1.0.0
```

## Utilisation

| Module | Route | Exemple |
|---|---|---|
| santé | `GET /sante` | `/sante` |
| math | `GET /factorielle/{n}` | `/factorielle/5` |
| math | `GET /premier/{n}` | `/premier/7` |
| math | `GET /pgcd/{a}/{b}` | `/pgcd/12/18` |
| math | `GET /fibonacci/{n}` | `/fibonacci/10` |
| texte | `GET /palindrome/{texte}` | `/palindrome/Radar` |
| texte | `GET /voyelles/{texte}` | `/voyelles/Bonjour` |
| texte | `GET /inverser/{texte}` | `/inverser/abc` |
| texte | `GET /mots/{texte}` | `/mots/un%20deux%20trois` |
| conversion | `GET /celsius/{valeur}` | `/celsius/100` |
| conversion | `GET /km-miles/{km}` | `/km-miles/10` |
| conversion | `GET /euros/{montant}/{devise}` | `/euros/100/USD` |
| conversion | `GET /kg-livres/{kg}` | `/kg-livres/10` |
| validation | `GET /email/{email}` | `/email/lea@mail.fr` |
| validation | `POST /mot-de-passe` | corps JSON `{"mdp": "Motdepasse1!"}` |
| validation | `GET /code-postal/{cp}` | `/code-postal/75001` |
| validation | `GET /telephone/{numero}` | `/telephone/0612345678` |
| lot | `POST /lot` | corps JSON `{"operation": "factorielle", "valeurs": [3, 5, -1]}` |

Exemple :

```bash
curl http://localhost:8000/factorielle/5
# {"resultat":{"n":5,"resultat":120},"erreur":null,"version":"1.1.0"}
```

Une entrée invalide renvoie une erreur **400** avec un message :

```bash
curl -i http://localhost:8000/factorielle/-1
# HTTP/1.1 400 Bad Request
# {"resultat":null,"erreur":"n doit être positif","version":"1.1.0"}
```

Notes : les taux de `/euros` sont fixes et indicatifs (USD, GBP, JPY, CHF). Le mot de passe est envoyé dans le corps JSON d'une requête `POST`, jamais dans l'URL (une URL finit dans les logs et l'historique).

Exemple de requête POST :

```bash
curl -X POST http://localhost:8000/mot-de-passe \
  -H "Content-Type: application/json" \
  -d '{"mdp": "Motdepasse1!"}'
# {"resultat":{"robuste":true},"erreur":null,"version":"1.1.0"}
```

## Format de réponse

Toutes les routes, erreurs comprises, renvoient le même format :

```json
{"resultat": ..., "erreur": null, "version": "1.1.0"}
```

En cas d'erreur, `resultat` vaut `null` et `erreur` contient le message. Le code HTTP reste le bon (200, 400, 404...).

## Traitement par lot

`POST /lot` applique une opération à une liste de valeurs en un seul appel. Une valeur invalide a son propre message d'erreur sans faire échouer les autres.

```bash
curl -X POST http://localhost:8000/lot \
  -H "Content-Type: application/json" \
  -d '{"operation": "factorielle", "valeurs": [3, 5, -1]}'
```

Opérations disponibles : factorielle, est_premier, fibonacci, est_palindrome, compter_voyelles, inverser, compter_mots, celsius_fahrenheit, km_miles, kg_livres, email_valide, code_postal, telephone_valide. Une opération inconnue renvoie une erreur 400.

## Tests

```bash
pytest -v                          # lancer les tests
pytest --cov=app --cov-report=term # avec la couverture (80 % minimum)
ruff check .                       # vérifier le style
```

## Contribuer

1. Créer une issue qui décrit la tâche.
2. Partir d'un `main` à jour et créer une branche `type/numéro-description` (par exemple `feat/12-factorielle`).
3. Faire des commits atomiques au format Conventional Commits (`feat(math): ajoute factorielle`).
4. Ouvrir une pull request vers `main` avec `Closes #numéro` : la CI doit être verte.
5. Après relecture et approbation, fusionner puis supprimer la branche.

## Équipe

| Membre | Contribution |
|---|---|
| @oulhamidmed-design | Projet réalisé seul : modules math, texte, conversion et validation, CI/CD, Docker, documentation |
