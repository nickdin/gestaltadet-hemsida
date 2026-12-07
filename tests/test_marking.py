"""Every text says who wrote it, in one line for the whole text, and a text that does not stops the build."""

import pytest

from builder.errors import BuildError


@pytest.mark.parametrize(
    ("marking", "line"),
    [
        ("authorship: owner", "Skriven av Nicklas Grandin"),
        (
            "authorship: owner-ai-edited\napproved: 2026-12-01",
            "Skriven av Nicklas Grandin, redigerad av AI · godkänd 2026-12-01",
        ),
        (
            "authorship: ai-approved\napproved: 2026-11-24",
            "Skriven av AI · granskad och godkänd av Nicklas Grandin 2026-11-24",
        ),
        ("authorship: ai-unreviewed", "Skriven av AI · inte granskad"),
    ],
)
def test_page_says_who_wrote_the_text(home, marking, line):
    home.write("articles/formagan.md", "# Förmågan\n\nEn text.\n", marking)
    home.build()
    assert f'<a href="https://gestaltadet.se/katalog/authorship/">{line}</a>' in home.page("artiklar/formagan")


def test_about_page_says_who_wrote_it(home):
    home.write("pages/om-mig.md", "# Om mig\n\nJag.\n", "authorship: owner")
    home.build()
    assert ">Skriven av Nicklas Grandin</a>" in home.page("om-mig")


@pytest.mark.parametrize("path", ["articles/formagan.md", "pages/om-mig.md"])
def test_text_without_marking_stops_the_build(home, path):
    home.write(path, "# Titel\n\nEn text.\n", marking=None)
    with pytest.raises(BuildError, match=f"{path}: .*märkning"):
        home.build()
    assert not home.out.exists()


@pytest.mark.parametrize(
    ("marking", "problem"),
    [
        ("title: Förmågan", "saknar märkning"),
        ("authorship: nicklas", "okänt läge 'nicklas'"),
        ("authorship: [owner]", "okänt läge"),
        ("authorship: ai-approved", "saknar datum"),
        ("authorship: owner-ai-edited\napproved: i går", "saknar datum"),
        ("authorship: ai-unreviewed\napproved: 2026-12-01", "har ett datum"),
        ("authorship: : owner", "går inte att läsa"),
        ("bara ord", "går inte att läsa"),
    ],
)
def test_wrong_marking_stops_the_build(home, marking, problem):
    home.write("articles/formagan.md", "# Förmågan\n\nEn text.\n", marking)
    with pytest.raises(BuildError, match=f"articles/formagan.md: .*{problem}"):
        home.build()
