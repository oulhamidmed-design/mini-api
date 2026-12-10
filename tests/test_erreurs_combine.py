from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.erreurs import installer_gestionnaires


def test_message_precis_et_chemin_ensemble():
    app = FastAPI()
    installer_gestionnaires(app)

    @app.get("/double/{n}")
    def double(n: int):
        return {"n": n * 2}

    r = TestClient(app).get("/double/abc")
    assert r.status_code == 400
    assert r.json() == {
        "detail": "entrée invalide : type de paramètre incorrect",
        "chemin": "/double/abc",
    }
