"""Fonctions de recherche pour un catalogue pedagogique d'aromes."""

from dataclasses import dataclass
import unicodedata
from typing import Iterable


@dataclass(frozen=True)
class Aroma:
    """Un arome et ses informations metier disponibles."""

    name: str
    family: str | None = None
    applications: tuple[str, ...] = ()
    description: str | None = None
    price_eur: float | None = None
    lead_time_days: int | None = None
    thermal_stability: bool | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Le nom de l'arome est obligatoire.")
        if not isinstance(self.applications, tuple):
            raise TypeError("applications doit etre un tuple de chaines.")
        if any(not isinstance(application, str) for application in self.applications):
            raise TypeError("Chaque application doit etre une chaine.")
        if self.price_eur is not None and self.price_eur < 0:
            raise ValueError("Le prix ne peut pas etre negatif.")
        if self.lead_time_days is not None and self.lead_time_days < 0:
            raise ValueError("Le delai ne peut pas etre negatif.")


def _normalize(value: str) -> str:
    """Normalise la casse, les espaces et les accents pour la recherche."""
    decomposed = unicodedata.normalize("NFKD", value.casefold().strip())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def _validate_query(query: str) -> str:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Le critere de recherche ne peut pas etre vide.")
    return _normalize(query)


def search_by_name(catalogue: Iterable[Aroma], query: str) -> list[Aroma]:
    """Recherche les aromes dont le nom contient query."""
    normalized_query = _validate_query(query)
    return [
        aroma
        for aroma in catalogue
        if normalized_query in _normalize(aroma.name)
    ]


def search_by_family(catalogue: Iterable[Aroma], query: str) -> list[Aroma]:
    """Recherche les aromes dont la famille contient query."""
    normalized_query = _validate_query(query)
    return [
        aroma
        for aroma in catalogue
        if aroma.family
        and normalized_query in _normalize(aroma.family)
    ]


def search_by_application(catalogue: Iterable[Aroma], query: str) -> list[Aroma]:
    """Recherche les aromes compatibles avec une application contenant query."""
    normalized_query = _validate_query(query)
    return [
        aroma
        for aroma in catalogue
        if any(
            normalized_query in _normalize(application)
            for application in aroma.applications
        )
    ]
