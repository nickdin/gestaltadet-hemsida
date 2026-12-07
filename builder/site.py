"""Builds the home page: reads every text, renders every page, and writes them only when all of them are right."""

from html import escape
from pathlib import Path

from builder.catalogue import Concept, read_concepts
from builder.errors import BuildError
from builder.markdown import render
from builder.page import CATALOGUE, page
from builder.texts import Text, read_text

PAGE_CSS = Path(__file__).with_name("page.css")


def build_site(source: Path, out: Path, catalogue: str) -> None:
    """Build the home page in `source` into the folder `out`, against the list published by `catalogue`, a folder or an address."""
    concepts = read_concepts(catalogue)
    articles = [read_text(source, path) for path in sorted((source / "articles").glob("*.md"))]
    about = read_text(source, source / "pages" / "om-mig.md")
    texts = {f"artiklar/{article.slug}/": article for article in articles} | {"om-mig/": about}

    files = {
        "index.html": page("", "Artiklar", _article_list(articles)),
        "static/page.css": PAGE_CSS.read_text(encoding="utf-8"),
        "static/grafisk-profil.css": (source / "docs" / "grafisk-profil.css").read_text(encoding="utf-8"),
    }
    problems: list[str] = []
    for address, text in texts.items():
        main, wrong = _main(text, concepts)
        problems += [f"{text.name}: {line}" for line in wrong]
        files[address + "index.html"] = page(address, text.title, main)
    if problems:
        raise BuildError("\n".join(problems))

    for path, content in files.items():
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def _main(text: Text, concepts: dict[str, Concept]) -> tuple[str, list[str]]:
    """The text as HTML with its marking under it, and what is wrong in it."""
    html, problems = render(text.body, concepts)
    marking = f'<p class="authorship authorship-{text.state}"><a href="{CATALOGUE}authorship/">{text.marking}</a></p>\n'
    return html + marking, problems


def _article_list(articles: list[Text]) -> str:
    entries = "\n".join(
        f'<li><a href="artiklar/{article.slug}/">{escape(article.title)}</a></li>'
        for article in sorted(articles, key=lambda article: article.title)
    )
    return f"<h1>Artiklar</h1>\n<ul>\n{entries}\n</ul>\n"
