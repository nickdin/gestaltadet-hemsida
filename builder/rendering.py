"""Turns a text's Markdown into HTML. The home page's own two things have a module each: `terms.py` and `drawings.py`."""

from dataclasses import dataclass

from markdown_it import MarkdownIt
from markdown_it.token import Token

from builder import drawings, terms
from builder.catalogue import Concept


@dataclass(frozen=True)
class Rendered:
    """A text as HTML. `problems` has one line for each thing to correct in the text before it can be published."""

    title: str
    html: str
    problems: list[str]


def render(body: str, concepts: dict[str, Concept]) -> Rendered:
    problems: list[str] = []
    env = {"concepts": concepts, "problems": problems}
    markdown = MarkdownIt("commonmark").enable("table")
    terms.install(markdown)
    drawings.install(markdown)
    tokens = markdown.parse(body, env)
    title = _title(tokens)
    if not title:
        problems.append("texten saknar titel, en rad som börjar med '# '")
    return Rendered(title, markdown.renderer.render(tokens, markdown.options, env), problems)


def _title(tokens: list[Token]) -> str:
    """The words of the first heading of the highest level, without its markup."""
    for opening, heading in zip(tokens, tokens[1:]):
        if opening.type == "heading_open" and opening.tag == "h1":
            return "".join(part.content for part in heading.children or [] if part.type in ("text", "code_inline"))
    return ""
