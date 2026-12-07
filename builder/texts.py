"""The home page's own texts: Markdown files with a title and a marking that says who wrote them."""

from dataclasses import dataclass
from pathlib import Path

import yaml

from builder.errors import BuildError
from builder.marking import read_marking


@dataclass(frozen=True)
class Text:
    """One text. `name` is its path in the repository, `slug` its part of the address, `body` the Markdown with the title.

    `state` and `marking` say who wrote it: the state's name, and the line the page shows.
    """

    name: str
    slug: str
    title: str
    body: str
    state: str
    marking: str


def read_text(source: Path, path: Path) -> Text:
    name = path.relative_to(source).as_posix()
    front, body = _split(name, path.read_text(encoding="utf-8"))
    state, marking = read_marking(name, front)
    title = next((line[2:].strip() for line in body.splitlines() if line.startswith("# ")), None)
    if not title:
        raise BuildError(f"{name}: texten saknar titel, en rad som börjar med '# '")
    return Text(name, path.stem, title, body, state, marking)


def _split(name: str, content: str) -> tuple[dict, str]:
    """The front matter between the two `---` lines at the top, and the rest. A text without front matter has an empty one."""
    if not content.startswith("---\n"):
        return {}, content
    front, end, body = content[4:].partition("\n---\n")
    try:
        fields = yaml.safe_load(front) if end else None
    except yaml.YAMLError as error:
        raise BuildError(f"{name}: raderna mellan --- överst går inte att läsa: {error}") from error
    if not isinstance(fields, dict):
        raise BuildError(f"{name}: raderna mellan --- överst går inte att läsa som namn och värde")
    return fields, body
