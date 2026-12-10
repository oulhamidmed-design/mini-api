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


def test_route_email():
    r = client.get("/email/lea@mail.fr")
    assert r.status_code == 200
    assert r.json() == ok({"email": "lea@mail.fr", "valide": True})


def test_route_email_invalide():
    r = client.get("/email/pas-un-email")
    assert r.status_code == 200
    assert r.json()["resultat"]["valide"] is False


def test_route_email_vide():
    est_erreur(client.get("/email/%20"))


def test_route_code_postal():
    r = client.get("/code-postal/75001")
    assert r.status_code == 200
    assert r.json() == ok({"code_postal": "75001", "valide": True})


def test_route_code_postal_invalide():
    assert client.get("/code-postal/99999").json()["resultat"]["valide"] is False


def test_route_code_postal_vide():
    est_erreur(client.get("/code-postal/%20"))
