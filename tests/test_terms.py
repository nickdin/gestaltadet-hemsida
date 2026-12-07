"""A term in an article is a link to the concept's page, and a link to a concept the catalogue does not list stops the build."""

import re
from pathlib import Path

import pytest

from builder.errors import BuildError

REPOSITORY = Path(__file__).parent.parent


def test_term_links_to_the_concepts_page(home):
    home.write("articles/formagan.md", "# Förmågan\n\nEn [[C-069 Verksamhetsförmåga|verksamhetsförmåga]] och en [[C-055 Lösning]].\n")
    home.build()
    page = home.page("artiklar/formagan")
    assert '<a href="https://gestaltadet.se/katalog/file/C-069/index.html">verksamhetsförmåga</a>' in page
    assert '<a href="https://gestaltadet.se/katalog/file/C-055/index.html">Lösning</a>' in page


def test_term_may_be_any_of_the_concepts_listed_terms(home):
    home.write("articles/formagan.md", "# Förmågan\n\n[[C-108 Affärsperspektiv|perspektivet]]\n")
    home.build()
    assert "file/C-108/index.html" in home.page("artiklar/formagan")


def test_term_in_a_table_is_a_link(home):
    home.write("articles/formagan.md", "# Förmågan\n\n| Begrepp | Svar |\n| --- | --- |\n| [[C-055 Lösning\\|lösningen]] | hur |\n")
    home.build()
    assert '<td><a href="https://gestaltadet.se/katalog/file/C-055/index.html">lösningen</a></td>' in home.page("artiklar/formagan")


def test_code_is_left_as_written(home):
    home.write("articles/formagan.md", "# Förmågan\n\n`[[C-999 Påhitt]]`\n\n```\n[[C-999 Påhitt]]\n```\n")
    home.build()
    assert home.page("artiklar/formagan").count("[[C-999 Påhitt]]") == 2


def test_link_in_raw_html_stops_the_build(home):
    home.write("articles/formagan.md", "# Förmågan\n\n<details>\n[[C-055 Lösning|lösningen]]\n</details>\n")
    with pytest.raises(BuildError, match=r"articles/formagan.md: \[\[C-055 Lösning\|lösningen\]\].*HTML"):
        home.build()


@pytest.mark.parametrize("article", sorted((REPOSITORY / "articles").glob("*.md")), ids=lambda path: path.stem)
def test_copy_of_a_real_article_with_an_unknown_id_stops_the_build(home, article):
    written = article.read_text(encoding="utf-8")
    links = re.findall(r"(\[\[(C-\d+) ([^|\]]+)[^\]]*\]\])", written)
    assert links, "an article links its terms to the catalogue"
    home.list_concepts({"terms": [{"id": id, "term": term, "href": f"file/{id}/index.html"} for _, id, term in links]})
    copy = home.source / "articles" / "kopia.md"
    copy.write_text(written, encoding="utf-8")
    home.build()

    link, id, _ = links[0]
    wrong = link.replace(id, "C-999")
    copy.write_text(written.replace(link, wrong, 1), encoding="utf-8")
    with pytest.raises(BuildError, match=re.escape(f"articles/kopia.md: {wrong} pekar på ett begrepp som inte finns")):
        home.build()


def test_every_wrong_link_is_named_and_no_page_is_written(home):
    home.write("articles/formagan.md", "# Förmågan\n\n[[C-998 Ett]] och [[C-999 Två|två]]\n")
    home.write("pages/om-mig.md", "# Om mig\n\n[[C-997 Tre]]\n")
    with pytest.raises(BuildError) as stopped:
        home.build()
    assert "articles/formagan.md: [[C-998 Ett]]" in str(stopped.value)
    assert "articles/formagan.md: [[C-999 Två|två]]" in str(stopped.value)
    assert "pages/om-mig.md: [[C-997 Tre]]" in str(stopped.value)
    assert not home.out.exists()


def test_renamed_concept_stops_the_build_and_says_its_terms(home):
    home.write("articles/formagan.md", "# Förmågan\n\n[[C-108 Strategivy|vyn]]\n")
    with pytest.raises(BuildError, match=r"\[\[C-108 Strategivy\|vyn\]\].*Affärsperspektiv, Strategiperspektiv"):
        home.build()


@pytest.mark.parametrize("link", ["[[Lösning]]", "[[C-055 Lösning|lösning]", "[[C-055 Lösning|]]", "[[formbibliotek|Formbiblioteken]]"])
def test_link_written_wrong_stops_the_build(home, link):
    home.write("articles/formagan.md", f"# Förmågan\n\nEn {link} här.\n")
    with pytest.raises(BuildError, match=r"articles/formagan.md: \[\["):
        home.build()


@pytest.mark.parametrize("content", [None, "inte json", '{"concepts": []}', '{"terms": []}'])
def test_list_that_cannot_be_read_stops_the_build(home, content):
    concept_list = home.catalogue / "search-index.json"
    concept_list.unlink()
    if content is not None:
        concept_list.write_text(content, encoding="utf-8")
    with pytest.raises(BuildError, match="search-index.json"):
        home.build()
