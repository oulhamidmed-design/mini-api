import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.validation import telephone_valide

client = TestClient(app)


def test_telephone_normal():
    assert telephone_valide("0612345678") is True
    assert telephone_valide("06.12.34.56.78") is True


def test_telephone_limite():
    assert telephone_valide("0012345678") is False
    assert telephone_valide("061234") is False


def test_telephone_erreur():
    with pytest.raises(ValueError):
        telephone_valide("  ")


def test_route_telephone():
    r = client.get("/telephone/0612345678")
    assert r.status_code == 200
    assert r.json()["resultat"] == {"telephone": "0612345678", "valide": True}


def test_route_telephone_vide():
    assert client.get("/telephone/%20").status_code == 400
