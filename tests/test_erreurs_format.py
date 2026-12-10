from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.erreurs import VERSION, erreur_400, installer_gestionnaires, reponse


def creer_client():
    app = FastAPI()
    installer_gestionnaires(app)

    @app.get("/double/{n}")
    def double(n: int):
        return reponse({"n": n * 2})

    @app.get("/refus")
    def refus():
        raise erreur_400("refusé")

    return TestClient(app)


def test_reponse_succes():
    assert reponse({"a": 1}) == {"resultat": {"a": 1}, "erreur": None, "version": VERSION}


def test_reponse_erreur():
    assert reponse(erreur="oups") == {
        "resultat": None,
        "erreur": "oups",
        "version": VERSION,
    }


def test_succes_http():
    r = creer_client().get("/double/4")
    assert r.status_code == 200
    assert r.json() == {"resultat": {"n": 8}, "erreur": None, "version": "1.1.0"}


def test_erreur_400_metier():
    r = creer_client().get("/refus")
    assert r.status_code == 400
    assert r.json() == {"resultat": None, "erreur": "refusé", "version": "1.1.0"}


def test_type_invalide_message_precis_et_chemin():
    r = creer_client().get("/double/abc")
    assert r.status_code == 400
    corps = r.json()
    assert corps["resultat"] is None
    assert "type de paramètre incorrect" in corps["erreur"]
    assert "/double/abc" in corps["erreur"]
    assert corps["version"] == "1.1.0"


def test_route_inconnue_garde_le_format():
    r = creer_client().get("/nexiste-pas")
    assert r.status_code == 404
    assert r.json()["resultat"] is None
