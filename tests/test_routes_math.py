from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def ok(donnees):
    return {"resultat": donnees, "erreur": None, "version": "1.1.0"}


def est_erreur(r):
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"]
    assert r.json()["version"] == "1.1.0"


def test_route_factorielle():
    r = client.get("/factorielle/5")
    assert r.status_code == 200
    assert r.json() == ok({"n": 5, "resultat": 120})


def test_route_factorielle_negatif():
    r = client.get("/factorielle/-1")
    est_erreur(r)
    assert r.json()["erreur"] == "n doit être positif"


def test_route_factorielle_pas_un_entier():
    est_erreur(client.get("/factorielle/abc"))


def test_route_premier():
    r = client.get("/premier/7")
    assert r.status_code == 200
    assert r.json() == ok({"n": 7, "premier": True})


def test_route_premier_negatif():
    est_erreur(client.get("/premier/-3"))


def test_route_pgcd():
    r = client.get("/pgcd/12/18")
    assert r.status_code == 200
    assert r.json() == ok({"a": 12, "b": 18, "resultat": 6})


def test_route_pgcd_negatif():
    est_erreur(client.get("/pgcd/-1/5"))
