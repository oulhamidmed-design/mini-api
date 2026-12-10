from fastapi import APIRouter

from app.erreurs import erreur_400, reponse
from app.outils import math as outils_math

router = APIRouter()


@router.get("/factorielle/{n}")
def route_factorielle(n: int):
    try:
        return reponse({"n": n, "resultat": outils_math.factorielle(n)})
    except ValueError as e:
        raise erreur_400(str(e)) from e


@router.get("/premier/{n}")
def route_premier(n: int):
    try:
        return reponse({"n": n, "premier": outils_math.est_premier(n)})
    except ValueError as e:
        raise erreur_400(str(e)) from e


@router.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    try:
        return reponse({"a": a, "b": b, "resultat": outils_math.pgcd(a, b)})
    except ValueError as e:
        raise erreur_400(str(e)) from e


@router.get("/fibonacci/{n}")
def route_fibonacci(n: int):
    try:
        return reponse({"n": n, "resultat": outils_math.fibonacci(n)})
    except ValueError as e:
        raise erreur_400(str(e)) from e
