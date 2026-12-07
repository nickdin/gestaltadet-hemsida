"""The marking that says who wrote a text, in one of four states. The words are the catalogue's, so the site says it one way."""

from dataclasses import dataclass
from datetime import date, datetime

from builder.errors import BuildError

OWNER = "Nicklas Grandin"

WRITTEN = {
    "owner": f"Skriven av {OWNER}",
    "ai-unreviewed": "Skriven av AI · inte granskad",
}
# The two states that are an approval. The day it was given ends the line.
APPROVED = {
    "owner-ai-edited": f"Skriven av {OWNER}, redigerad av AI · godkänd",
    "ai-approved": f"Skriven av AI · granskad och godkänd av {OWNER}",
}


@dataclass(frozen=True)
class Marking:
    state: str
    line: str  # what the page says


def read_marking(name: str, front: dict) -> Marking:
    """The marking of the text called `name`, read from its front matter."""
    state, approved = front.get("authorship"), front.get("approved")
    if state is None:
        raise BuildError(f"{name}: texten saknar märkning, raden 'authorship:' överst i filen")
    if not isinstance(state, str) or state not in WRITTEN | APPROVED:
        raise BuildError(f"{name}: märkningen har ett okänt läge {state!r}; lägena är {', '.join(WRITTEN | APPROVED)}")
    if state in WRITTEN:
        if approved is not None:
            raise BuildError(f"{name}: märkningen {state} har ett datum, men läget är inget godkännande")
        return Marking(state, WRITTEN[state])
    if not isinstance(approved, date) or isinstance(approved, datetime):
        raise BuildError(f"{name}: märkningen {state} saknar datum, raden 'approved: ÅÅÅÅ-MM-DD'")
    return Marking(state, f"{APPROVED[state]} {approved.isoformat()}")
