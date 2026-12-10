import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.math import fibonacci

client = TestClient(app)


def test_fibonacci_normal():
    assert fibonacci(10) == 55


def test_fibonacci_limite():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1


def test_fibonacci_erreur():
    with pytest.raises(ValueError):
        fibonacci(-1)


def test_route_fibonacci():
    r = client.get("/fibonacci/10")
    assert r.status_code == 200
    assert r.json()["resultat"] == {"n": 10, "resultat": 55}


def test_route_fibonacci_negatif():
    assert client.get("/fibonacci/-1").status_code == 400
