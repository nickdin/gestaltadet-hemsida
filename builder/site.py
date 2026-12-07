"""Builds the home page: reads every text, renders every page, and writes them only when all of them are right."""

from html import escape
from pathlib import Path

from builder.catalogue import ADDRESS, read_concepts
from builder.errors import BuildError
from builder.marking import Marking
from builder.page import page
from builder.rendering import render
from builder.texts import read_text

PAGE_CSS = Path(__file__).with_name("page.css")


def build_site(source: Path, out: Path, catalogue: str) -> None:
    """Build the home page in `source` into the folder `out`, against the list published by `catalogue`, a folder or an address."""
    concepts = read_concepts(catalogue)
    articles = [read_text(source, path) for path in sorted((source / "articles").glob("*.md"))]
    about = read_text(source, source / "pages" / "om-mig.md")

    files: dict[str, str] = {}
    titles: dict[str, str] = {}
    problems: list[str] = []
    for address, text in [(f"artiklar/{article.slug}/", article) for article in articles] + [("om-mig/", about)]:
        rendered = render(text.body, concepts)
        problems += [f"{text.name}: {problem}" for problem in rendered.problems]
        files[address + "index.html"] = page(address, rendered.title, rendered.html + _marking(text.marking))
        if text is not about:
            titles[address] = rendered.title
    if problems:
        raise BuildError("\n".join(problems))

    files["index.html"] = page("", "Artiklar", _article_list(titles))
    files["static/page.css"] = PAGE_CSS.read_text(encoding="utf-8")
    files["static/grafisk-profil.css"] = (source / "docs" / "grafisk-profil.css").read_text(encoding="utf-8")
    for path, content in files.items():
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def _marking(marking: Marking) -> str:
    """Who wrote the text, as a link to the catalogue's page about the marking."""
    return f'<p class="authorship authorship-{marking.state}"><a href="{ADDRESS}authorship/">{marking.line}</a></p>\n'


def _article_list(titles: dict[str, str]) -> str:
    """The articles by title. `titles` has each article's title by its address."""
    entries = "\n".join(
        f'<li><a href="{address}">{escape(title)}</a></li>' for address, title in sorted(titles.items(), key=lambda entry: entry[1])
    )
    return f"<h1>Artiklar</h1>\n<ul>\n{entries}\n</ul>\n"
