"""What the reader sees: the first page, the menu and the pages it leads to."""

import re

import pytest

from builder.errors import BuildError


def menu(page: str) -> list[tuple[str, str]]:
    nav = re.search(r"<nav.*?</nav>", page, re.DOTALL).group()
    return re.findall(r'<a href="([^"]*)"[^>]*>([^<]*)</a>', nav)


def test_first_page_lists_every_article_by_its_title(home):
    home.write("articles/kartlaggning.md", "# Kartläggning & beslut\n\nEn text.\n")
    home.build()
    first = home.page("")
    assert '<a href="artiklar/formagan/">Förmågan</a>' in first
    assert '<a href="artiklar/kartlaggning/">Kartläggning &amp; beslut</a>' in first


def test_title_is_the_headings_words_without_markup(home):
    home.write("articles/formagan.md", "```\n# kod\n```\n\n# [[C-055 Lösning|Lösningen]] och *annat*\n")
    home.build()
    assert '<a href="artiklar/formagan/">Lösningen och annat</a>' in home.page("")
    assert "<title>Lösningen och annat - GestaltaDet</title>" in home.page("artiklar/formagan")


def test_text_without_title_stops_the_build(home):
    home.write("articles/formagan.md", "En text.\n")
    with pytest.raises(BuildError, match="articles/formagan.md: .*titel"):
        home.build()


def test_menu_has_three_choices_on_every_page(home):
    home.build()
    catalogue = ("https://gestaltadet.se/katalog/", "Katalog")
    assert menu(home.page("")) == [("./", "Artiklar"), catalogue, ("om-mig/", "Om mig")]
    assert menu(home.page("om-mig")) == [("../", "Artiklar"), catalogue, ("../om-mig/", "Om mig")]
    assert menu(home.page("artiklar/formagan")) == [("../../", "Artiklar"), catalogue, ("../../om-mig/", "Om mig")]


def test_wordmark_leads_to_the_first_page(home):
    home.build()
    assert '<p class="site"><a href="../../">GestaltaDet</a></p>' in home.page("artiklar/formagan")


def test_about_page_has_the_contact_section(home):
    home.build()
    about = home.page("om-mig")
    assert "<h1>Om mig</h1>" in about
    assert "<h2>Kontakt</h2>" in about


def test_pages_carry_the_graphic_profile(home):
    home.build()
    assert "--gd-teal: #2D6A6A" in (home.out / "static/grafisk-profil.css").read_text(encoding="utf-8")
    assert '<link rel="stylesheet" href="../../static/grafisk-profil.css">' in home.page("artiklar/formagan")
