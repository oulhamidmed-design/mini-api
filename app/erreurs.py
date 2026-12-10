"""Gestion des erreurs et format de réponse commun (fichier partagé par tous les modules)."""

from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

VERSION = "1.1.0"


def reponse(resultat: Any = None, erreur: str | None = None) -> dict:
    """Construit le format de réponse unique de l'API."""
    return {"resultat": resultat, "erreur": erreur, "version": VERSION}


def erreur_400(message: str) -> HTTPException:
    """Construit l'erreur HTTP 400 renvoyée quand l'entrée est invalide."""
    return HTTPException(status_code=400, detail=message)


def installer_gestionnaires(app: FastAPI) -> None:
    """Fait renvoyer le format commun pour toutes les erreurs."""

    @app.exception_handler(StarletteHTTPException)
    async def erreur_http(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code, content=reponse(erreur=str(exc.detail))
        )

    @app.exception_handler(RequestValidationError)
    async def entree_invalide(request: Request, exc: RequestValidationError):
        message = (
            "entrée invalide : type de paramètre incorrect "
            f"(chemin : {request.url.path})"
        )
        return JSONResponse(status_code=400, content=reponse(erreur=message))
