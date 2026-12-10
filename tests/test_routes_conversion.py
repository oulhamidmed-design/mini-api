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


def test_route_celsius():
    r = client.get("/celsius/100")
    assert r.status_code == 200
    assert r.json() == ok({"celsius": 100.0, "fahrenheit": 212.0})


def test_route_celsius_sous_le_zero_absolu():
    est_erreur(client.get("/celsius/-300"))


def test_route_celsius_pas_un_nombre():
    est_erreur(client.get("/celsius/abc"))


def test_route_km_miles():
    r = client.get("/km-miles/10")
    assert r.status_code == 200
    assert r.json() == ok({"km": 10.0, "miles": 6.2137})


def test_route_km_miles_negatif():
    est_erreur(client.get("/km-miles/-1"))


def test_route_euros():
    r = client.get("/euros/100/usd")
    assert r.status_code == 200
    assert r.json() == ok({"euros": 100.0, "devise": "USD", "resultat": 108.0})


def test_route_euros_devise_inconnue():
    est_erreur(client.get("/euros/100/XXX"))
