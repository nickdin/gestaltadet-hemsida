"""The command the workflow runs."""

from builder.__main__ import main


def arguments(home) -> list[str]:
    return [str(home.out), "--source", str(home.source), "--catalogue", str(home.catalogue)]


def test_command_builds_the_home_page(home):
    assert main(arguments(home)) == 0
    assert "Artiklar" in home.page("")


def test_command_fails_and_says_why(home, capsys):
    home.write("articles/formagan.md", "# Förmågan\n\n[[C-999 Påhitt|påhittet]]\n")
    assert main(arguments(home)) == 1
    assert "articles/formagan.md: [[C-999 Påhitt|påhittet]]" in capsys.readouterr().err
