from fastapi import APIRouter
from pydantic import BaseModel

from app.erreurs import erreur_400
from app.outils import validation as outils_validation

router = APIRouter()


@router.get("/email/{email}")
def route_email(email: str):
    try:
        return {"email": email, "valide": outils_validation.email_valide(email)}
    except ValueError as e:
        raise erreur_400(str(e)) from e


class CorpsMotDePasse(BaseModel):
    mdp: str


@router.post("/mot-de-passe")
def route_mdp(corps: CorpsMotDePasse):
    # Le mot de passe voyage dans le corps JSON (jamais dans l'URL)
    # et n'est volontairement pas renvoyé dans la réponse.
    try:
        return {"robuste": outils_validation.mdp_robuste(corps.mdp)}
    except ValueError as e:
        raise erreur_400(str(e)) from e


@router.get("/code-postal/{cp}")
def route_code_postal(cp: str):
    try:
        return {"code_postal": cp, "valide": outils_validation.code_postal(cp)}
    except ValueError as e:
        raise erreur_400(str(e)) from e
