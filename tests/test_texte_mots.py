import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import compter_mots

client = TestClient(app)


def test_compter_mots_normal():
    assert compter_mots("un deux trois") == 3


def test_compter_mots_limite():
    assert compter_mots("a") == 1
    assert compter_mots("  deux   mots  ") == 2


def test_compter_mots_erreur():
    with pytest.raises(ValueError):
        compter_mots("   ")


def test_route_mots():
    r = client.get("/mots/un%20deux%20trois")
    assert r.status_code == 200
    assert r.json()["resultat"] == {"texte": "un deux trois", "mots": 3}


def test_route_mots_texte_vide():
    assert client.get("/mots/%20").status_code == 400
