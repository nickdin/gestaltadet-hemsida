"""The marking that says who wrote a text, in one of four states. The words are the catalogue's, so the site says it one way."""

from datetime import date, datetime

from builder.errors import BuildError

OWNER = "Nicklas Grandin"

# Each state's line on the page. A state whose line has a date is an approval, and the date is the day it was given.
LINES = {
    "owner": f"Skriven av {OWNER}",
    "owner-ai-edited": f"Skriven av {OWNER}, redigerad av AI · godkänd {{date}}",
    "ai-approved": f"Skriven av AI · granskad och godkänd av {OWNER} {{date}}",
    "ai-unreviewed": "Skriven av AI · inte granskad",
}


def read_marking(name: str, front: dict) -> tuple[str, str]:
    """The state and the line of the text called `name`, read from its front matter."""
    state, approved = front.get("authorship"), front.get("approved")
    if state is None:
        raise BuildError(f"{name}: texten saknar märkning, raden 'authorship:' överst i filen")
    if not isinstance(state, str) or state not in LINES:
        raise BuildError(f"{name}: märkningen har ett okänt läge {state!r}; lägena är {', '.join(LINES)}")
    line = LINES[state]
    if "{date}" not in line:
        if approved is not None:
            raise BuildError(f"{name}: märkningen {state} har ett datum, men läget är inget godkännande")
        return state, line
    if not isinstance(approved, date) or isinstance(approved, datetime):
        raise BuildError(f"{name}: märkningen {state} saknar datum, raden 'approved: ÅÅÅÅ-MM-DD'")
    return state, line.format(date=approved.isoformat())
