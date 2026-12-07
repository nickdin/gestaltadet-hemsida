"""A drawing in an article is shown from the catalogue, where it lies."""

import pytest

from builder.errors import BuildError


def test_drawing_is_shown_from_the_catalogue_with_a_link_to_the_drawings_page(home):
    home.write(
        "articles/formagan.md",
        "# Förmågan\n\n![Två vägar](<https://gestaltadet.se/katalog/drawing/layout/Arkitektur/Två vägar till förmåga.drawio.svg>)\n",
    )
    home.build()
    page = home.page("artiklar/formagan")
    assert (
        '<figure class="picture">\n<img src="https://gestaltadet.se/katalog/drawing/layout/Arkitektur/'
        'Tv%C3%A5%20v%C3%A4gar%20till%20f%C3%B6rm%C3%A5ga.drawio.svg" alt="Två vägar" loading="lazy">\n</figure>'
    ) in page
    # The catalogue's drawings page gives each drawing's heading an id made from its path, with "-" for spaces and slashes.
    assert (
        '<p><a href="https://gestaltadet.se/katalog/drawings/index.html#layout-Arkitektur-'
        'Tv%C3%A5-v%C3%A4gar-till-f%C3%B6rm%C3%A5ga">Två vägar</a></p>'
    ) in page


def test_drawing_that_shares_its_paragraph_stops_the_build(home):
    drawing = "![Karta](https://gestaltadet.se/katalog/drawing/layout/Exempel/Karta.drawio.svg)"
    home.write("articles/formagan.md", f"# Förmågan\n\n{drawing}\n{drawing}\n")
    with pytest.raises(BuildError, match="articles/formagan.md: bilden Karta .*eget stycke"):
        home.build()


@pytest.mark.parametrize("text", ["![Karta](<../layout/Exempel/Karta.drawio.svg>)", "Se ![Karta](karta.svg) här."])
def test_picture_that_is_not_in_the_catalogue_stops_the_build(home, text):
    home.write("articles/formagan.md", f"# Förmågan\n\n{text}\n")
    with pytest.raises(BuildError, match="articles/formagan.md: bilden Karta"):
        home.build()
