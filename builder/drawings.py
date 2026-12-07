"""A drawing in a text is shown from the catalogue, with a link under it to the same drawing on the catalogue's drawings page."""

import re
from html import escape
from urllib.parse import quote, unquote

from markdown_it import MarkdownIt
from markdown_it.rules_core import StateCore
from markdown_it.token import Token

from builder.catalogue import ADDRESS

DRAWINGS = ADDRESS + "drawing/"
SUFFIX = ".drawio.svg"


def install(markdown: MarkdownIt) -> None:
    markdown.core.ruler.push("drawing", _drawing)


def _drawing(state: StateCore) -> None:
    """A paragraph that is one drawing becomes a figure. A picture anywhere else, or from anywhere else, is a problem."""
    tokens: list[Token] = []
    for token in state.tokens:
        pictures = [child for child in token.children or [] if child.type == "image"]
        alone = len(pictures) == 1 and len(token.children or []) == 1 and tokens[-1].type == "paragraph_open"
        for picture in pictures:
            if not str(picture.attrs["src"]).startswith(DRAWINGS):
                state.env["problems"].append(f"bilden {picture.content} ligger inte i katalogen; dess adress ska börja med {DRAWINGS}")
            elif not alone:
                state.env["problems"].append(f"bilden {picture.content} ska stå i ett eget stycke")
        if alone:
            tokens[-1] = Token("html_block", "", 0, content=_figure(pictures[0]))
        elif not (token.type == "paragraph_close" and tokens[-1].type == "html_block"):
            tokens.append(token)
    state.tokens = tokens


def _figure(picture: Token) -> str:
    address, name = str(picture.attrs["src"]), escape(picture.content)
    # The drawings page makes each drawing's anchor from its path: every run of other characters than letters, digits and _ is a "-".
    path = unquote(address.removeprefix(DRAWINGS)).removesuffix(SUFFIX)
    anchor = quote(re.sub(r"\W+", "-", path).strip("-"))
    return (
        f'<figure class="picture">\n<img src="{escape(address)}" alt="{name}" loading="lazy">\n</figure>\n'
        f'<p><a href="{ADDRESS}drawings/index.html#{anchor}">{name}</a></p>\n'
    )
