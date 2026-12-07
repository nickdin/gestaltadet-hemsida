"""A small home page to build: two texts and a catalogue list with three concepts."""

import json
from pathlib import Path

import pytest

from builder.site import build_site

# The shape of the catalogue's published search-index.json, cut down to three concepts. C-108 has two terms.
CATALOGUE_LIST = {
    "terms": [
        {"term": "Verksamhetsförmåga", "id": "C-069", "language": "sv", "href": "file/C-069/index.html"},
        {"term": "Strategiperspektiv", "id": "C-108", "language": "sv", "href": "file/C-108/index.html"},
        {"term": "Affärsperspektiv", "id": "C-108", "language": "sv", "href": "file/C-108/index.html"},
        {"term": "Lösning", "id": "C-055", "language": "sv", "href": "file/C-055/index.html"},
    ],
    "documents": [],
}


class Home:
    """A source folder to write texts in, and the site built from it."""

    def __init__(self, folder: Path):
        self.source = folder / "source"
        self.out = folder / "site"
        self.catalogue = folder / "catalogue"
        for part in (self.source / "articles", self.source / "pages", self.source / "docs", self.catalogue):
            part.mkdir(parents=True)
        (self.source / "docs" / "grafisk-profil.css").write_text(":root { --gd-teal: #2D6A6A; }\n", encoding="utf-8")
        self.list_concepts(CATALOGUE_LIST)
        self.write("articles/formagan.md", "# Förmågan\n\nEn text.\n")
        self.write("pages/om-mig.md", "# Om mig\n\nJag.\n\n## Kontakt\n\nSkriv.\n")

    def list_concepts(self, concepts: dict) -> None:
        (self.catalogue / "search-index.json").write_text(json.dumps(concepts), encoding="utf-8")

    def write(self, path: str, body: str, marking: str | None = "authorship: ai-unreviewed") -> None:
        front = f"---\n{marking}\n---\n" if marking is not None else ""
        (self.source / path).write_text(front + body, encoding="utf-8")

    def build(self) -> None:
        build_site(self.source, self.out, str(self.catalogue))

    def page(self, path: str) -> str:
        return (self.out / path / "index.html").read_text(encoding="utf-8")


@pytest.fixture
def home(tmp_path):
    return Home(tmp_path)
