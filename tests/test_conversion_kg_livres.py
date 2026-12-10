import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.conversion import kg_livres

client = TestClient(app)


def test_kg_livres_normal():
    assert kg_livres(10) == 22.0462


def test_kg_livres_limite():
    assert kg_livres(0) == 0.0


def test_kg_livres_erreur():
    with pytest.raises(ValueError):
        kg_livres(-1)


def test_route_kg_livres():
    r = client.get("/kg-livres/10")
    assert r.status_code == 200
    assert r.json()["resultat"] == {"kg": 10.0, "livres": 22.0462}


def test_route_kg_livres_negatif():
    assert client.get("/kg-livres/-1").status_code == 400
