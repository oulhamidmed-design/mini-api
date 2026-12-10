from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_mdp_post_robuste():
    r = client.post("/mot-de-passe", json={"mdp": "Motdepasse1!"})
    assert r.status_code == 200
    assert r.json() == {"robuste": True}


def test_mdp_post_faible():
    r = client.post("/mot-de-passe", json={"mdp": "abc"})
    assert r.status_code == 200
    assert r.json() == {"robuste": False}


def test_mdp_post_vide_renvoie_400():
    assert client.post("/mot-de-passe", json={"mdp": ""}).status_code == 400


def test_mdp_post_corps_manquant_renvoie_400():
    assert client.post("/mot-de-passe", json={}).status_code == 400


def test_mdp_pas_renvoye_dans_la_reponse():
    r = client.post("/mot-de-passe", json={"mdp": "Motdepasse1!"})
    assert "Motdepasse1!" not in r.text


def test_mdp_n_est_plus_accepte_dans_l_url():
    assert client.get("/mot-de-passe/Motdepasse1!").status_code == 404
