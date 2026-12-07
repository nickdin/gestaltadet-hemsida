"""The catalogue's published list of concepts: the only thing the build knows about the catalogue's content.

The list is `search-index.json`, which holds every term of every concept that is not deprecated, with the concept's id and
the address of its page. It gives way to the documented list in nickdin/interlingua#1607 when that exists.
"""

import json
from dataclasses import dataclass
from pathlib import Path
from urllib.request import urlopen

from builder.errors import BuildError

ADDRESS = "https://gestaltadet.se/katalog/"  # where the home page's links to the catalogue lead
LIST = "search-index.json"


@dataclass(frozen=True)
class Concept:
    terms: frozenset[str]
    address: str  # the concept's page, counted from the catalogue's first page


def read_concepts(catalogue: str) -> dict[str, Concept]:
    """Every concept in the list by its id. `catalogue` is the catalogue's address or a folder it is written to."""
    place = f"{catalogue.rstrip('/')}/{LIST}"
    try:
        if place.startswith(("https://", "http://")):
            with urlopen(place, timeout=30) as answer:
                content = answer.read()
        else:
            content = Path(place).read_bytes()
        terms: dict[str, set[str]] = {}
        addresses: dict[str, str] = {}
        for entry in json.loads(content)["terms"]:
            terms.setdefault(entry["id"], set()).add(entry["term"])
            addresses[entry["id"]] = entry["href"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise BuildError(f"{place}: katalogens lista går inte att läsa: {error!r}") from error
    if not terms:
        raise BuildError(f"{place}: katalogens lista är tom")
    return {id: Concept(frozenset(names), addresses[id]) for id, names in terms.items()}
