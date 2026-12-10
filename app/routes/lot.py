"""Route POST /lot : applique une opération à une liste de valeurs."""

from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.erreurs import erreur_400, reponse
from app.outils import conversion as outils_conversion
from app.outils import math as outils_math
from app.outils import texte as outils_texte
from app.outils import validation as outils_validation

router = APIRouter()

# nom de l'opération -> (fonction, type attendu pour chaque valeur)
OPERATIONS = {
    "factorielle": (outils_math.factorielle, int),
    "est_premier": (outils_math.est_premier, int),
    "fibonacci": (outils_math.fibonacci, int),
    "est_palindrome": (outils_texte.est_palindrome, str),
    "compter_voyelles": (outils_texte.compter_voyelles, str),
    "inverser": (outils_texte.inverser, str),
    "compter_mots": (outils_texte.compter_mots, str),
    "celsius_fahrenheit": (outils_conversion.celsius_fahrenheit, float),
    "km_miles": (outils_conversion.km_miles, float),
    "kg_livres": (outils_conversion.kg_livres, float),
    "email_valide": (outils_validation.email_valide, str),
    "code_postal": (outils_validation.code_postal, str),
    "telephone_valide": (outils_validation.telephone_valide, str),
}


class CorpsLot(BaseModel):
    operation: str
    valeurs: list[Any] = Field(max_length=100)


def _type_ok(valeur: Any, attendu: type) -> bool:
    if isinstance(valeur, bool):
        return False
    if attendu is float:
        return isinstance(valeur, (int, float))
    return isinstance(valeur, attendu)


def _appliquer(fonction, attendu: type, valeur: Any) -> dict:
    """Une valeur invalide a son propre message sans faire échouer le lot."""
    if not _type_ok(valeur, attendu):
        message = f"type de valeur invalide (attendu : {attendu.__name__})"
        return {"valeur": valeur, "resultat": None, "erreur": message}
    try:
        return {"valeur": valeur, "resultat": fonction(valeur), "erreur": None}
    except (ValueError, OverflowError) as e:
        return {"valeur": valeur, "resultat": None, "erreur": str(e)}


@router.post("/lot")
def route_lot(corps: CorpsLot):
    if corps.operation not in OPERATIONS:
        choix = ", ".join(sorted(OPERATIONS))
        raise erreur_400(
            f"opération inconnue : {corps.operation} (choix possibles : {choix})"
        )
    fonction, attendu = OPERATIONS[corps.operation]
    resultats = [_appliquer(fonction, attendu, v) for v in corps.valeurs]
    return reponse({"operation": corps.operation, "resultats": resultats})
