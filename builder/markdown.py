"""Turns a text's Markdown into HTML, with two things of the home page's own: a term is a link to its concept's page in the
catalogue, and a drawing is shown from the catalogue with a link to its place on the catalogue's drawings page."""

import re
from html import escape
from urllib.parse import quote, unquote

from markdown_it import MarkdownIt
from markdown_it.rules_core import StateCore
from markdown_it.rules_inline import StateInline
from markdown_it.token import Token

from builder.catalogue import Concept
from builder.page import CATALOGUE

# [[C-069 Verksamhetsförmåga|verksamhetsförmåga]], or [[C-069 Verksamhetsförmåga]] where the term itself is the link's text.
TERM = re.compile(r"\[\[(?P<id>C-\d+) (?P<term>[^\[\]|\n]+)(?:\|(?P<shown>[^\[\]|\n]+))?\]\]")
DRAWINGS = CATALOGUE + "drawing/"
DRAWING_SUFFIX = ".drawio.svg"


def render(body: str, concepts: dict[str, Concept]) -> tuple[str, list[str]]:
    """The HTML, and one line for each thing in the text that has to be corrected before it can be published."""
    problems: list[str] = []
    markdown = MarkdownIt("commonmark").enable("table")
    markdown.inline.ruler.before("link", "term", _term)
    markdown.core.ruler.after("inline", "drawing", _drawing)
    html = markdown.render(body, {"concepts": concepts, "problems": problems})
    return html, problems


def _term(state: StateInline, silent: bool) -> bool:
    if not state.src.startswith("[[", state.pos):
        return False
    found = TERM.match(state.src, state.pos)
    if not found:
        if not silent:
            start = state.src[state.pos : state.pos + 50].split("\n")[0]
            state.env["problems"].append(f"{start} är ingen hel länk till ett begrepp; den skrivs [[C-069 Verksamhetsförmåga|förmågan]]")
        return False
    if not silent:
        concept = state.env["concepts"].get(found["id"])
        if concept is None:
            state.env["problems"].append(f"{found[0]} pekar på ett begrepp som inte finns i katalogens lista")
        elif found["term"] not in concept.terms:
            terms = ", ".join(sorted(concept.terms))
            state.env["problems"].append(f"{found[0]} har en term som begreppet inte har i katalogens lista; där heter {found['id']} {terms}")
        else:
            state.push("link_open", "a", 1).attrs = {"href": CATALOGUE + concept.address}
            state.push("text", "", 0).content = found["shown"] or found["term"]
            state.push("link_close", "a", -1)
    state.pos = found.end()
    return True


def _drawing(state: StateCore) -> None:
    """A paragraph that is one picture becomes a figure. Every picture has to lie in the catalogue."""
    tokens: list[Token] = []
    for token in state.tokens:
        pictures = [child for child in token.children or [] if child.type == "image"]
        for picture in pictures:
            if not str(picture.attrs["src"]).startswith(DRAWINGS):
                state.env["problems"].append(f"bilden {picture.content} ligger inte i katalogen; dess adress ska börja med {DRAWINGS}")
        alone = len(pictures) == 1 and len(token.children or []) == 1 and tokens[-1].type == "paragraph_open"
        if alone:
            tokens[-1] = Token("html_block", "", 0, content=_figure(pictures[0]))
        elif not (token.type == "paragraph_close" and tokens[-1].type == "html_block"):
            tokens.append(token)
    state.tokens = tokens


def _figure(picture: Token) -> str:
    address, name = str(picture.attrs["src"]), escape(picture.content)
    path = unquote(address.removeprefix(DRAWINGS)).removesuffix(DRAWING_SUFFIX)
    anchor = quote(re.sub(r"\W+", "-", path).strip("-"))
    return (
        f'<figure class="picture">\n<img src="{escape(address)}" alt="{name}" loading="lazy">\n</figure>\n'
        f'<p><a href="{CATALOGUE}drawings/index.html#{anchor}">{name}</a></p>\n'
    )
