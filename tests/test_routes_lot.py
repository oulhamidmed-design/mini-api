import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_lot_valide():
    r = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5]})
    assert r.status_code == 200
    assert r.json()["erreur"] is None
    assert r.json()["resultat"]["resultats"] == [
        {"valeur": 3, "resultat": 6, "erreur": None},
        {"valeur": 5, "resultat": 120, "erreur": None},
    ]


def test_lot_avec_une_valeur_invalide():
    r = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5, -1]})
    assert r.status_code == 200
    resultats = r.json()["resultat"]["resultats"]
    assert resultats[0]["resultat"] == 6
    assert resultats[1]["resultat"] == 120
    assert resultats[2] == {
        "valeur": -1,
        "resultat": None,
        "erreur": "n doit être positif",
    }


def test_lot_operation_inconnue():
    r = client.post("/lot", json={"operation": "inconnue", "valeurs": [1]})
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert "opération inconnue" in r.json()["erreur"]


def test_lot_corps_invalide():
    r = client.post("/lot", json={"operation": "factorielle"})
    assert r.status_code == 400
    assert r.json()["resultat"] is None


def test_lot_type_de_valeur_invalide():
    r = client.post(
        "/lot", json={"operation": "factorielle", "valeurs": ["abc", 2.5, True]}
    )
    assert r.status_code == 200
    for ligne in r.json()["resultat"]["resultats"]:
        assert ligne["resultat"] is None
        assert "type de valeur invalide" in ligne["erreur"]


@pytest.mark.parametrize(
    "operation, valeur, attendu",
    [
        ("factorielle", 5, 120),
        ("fibonacci", 10, 55),
        ("est_palindrome", "Radar", True),
        ("compter_mots", "un deux", 2),
        ("celsius_fahrenheit", 100, 212.0),
        ("kg_livres", 10, 22.0462),
        ("email_valide", "lea@mail.fr", True),
        ("telephone_valide", "0612345678", True),
    ],
)
def test_lot_une_operation_par_module(operation, valeur, attendu):
    r = client.post("/lot", json={"operation": operation, "valeurs": [valeur]})
    assert r.status_code == 200
    assert r.json()["resultat"]["resultats"][0]["resultat"] == attendu
