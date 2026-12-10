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


def test_route_palindrome():
    r = client.get("/palindrome/Radar")
    assert r.status_code == 200
    assert r.json() == ok({"texte": "Radar", "palindrome": True})


def test_route_palindrome_texte_vide():
    est_erreur(client.get("/palindrome/%20"))


def test_route_voyelles():
    r = client.get("/voyelles/Bonjour")
    assert r.status_code == 200
    assert r.json() == ok({"texte": "Bonjour", "voyelles": 3})


def test_route_voyelles_texte_vide():
    est_erreur(client.get("/voyelles/%20"))


def test_route_inverser():
    r = client.get("/inverser/abc")
    assert r.status_code == 200
    assert r.json() == ok({"texte": "abc", "resultat": "cba"})


def test_route_inverser_texte_vide():
    est_erreur(client.get("/inverser/%20"))
