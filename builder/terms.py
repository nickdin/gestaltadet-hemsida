"""A term in a text, [[C-069 Verksamhetsförmåga|verksamhetsförmåga]], becomes a link to the concept's page in the catalogue."""

import re

from markdown_it import MarkdownIt
from markdown_it.rules_core import StateCore
from markdown_it.rules_inline import StateInline

from builder.catalogue import ADDRESS

# The part after | is the link's text. Without it, the term itself is.
TERM = re.compile(r"\[\[(?P<id>C-\d+) (?P<term>[^\[\]|\n]+)(?:\|(?P<shown>[^\[\]|\n]+))?\]\]")


def install(markdown: MarkdownIt) -> None:
    markdown.inline.ruler.before("link", "term", _term)
    markdown.core.ruler.after("inline", "term_in_html", _term_in_html)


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
            state.push("link_open", "a", 1).attrs = {"href": ADDRESS + concept.address}
            state.push("text", "", 0).content = found["shown"] or found["term"]
            state.push("link_close", "a", -1)
    state.pos = found.end()
    return True


def _term_in_html(state: StateCore) -> None:
    """Markdown leaves raw HTML as it is, so a link there would be shown as written and never checked."""
    for token in state.tokens:
        for part in (token, *(token.children or [])):
            if part.type in ("html_block", "html_inline") and "[[" in part.content:
                line = next(line for line in part.content.splitlines() if "[[" in line)
                state.env["problems"].append(f"{line.strip()} står i HTML, där en term inte blir en länk; skriv stycket i Markdown")
