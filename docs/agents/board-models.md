# Board models

Which model runs which step of a `/work-the-board` run in this repo. The general table is `~/.claude/skills/work-the-board/SKILL.md` § 2a; this file is the exception that section allows, and `board-lint.py` and `board-prompt-check.sh` read the two lines below.

```
worker: fable
review: fable
```

## What it covers

Nicklas, 2026-12-07: text work runs on Fable, as in the catalogue.

A ticket is covered when its change writes or rewrites text a reader meets: an article, the first page, Om mig, a menu item or any other wording on the site, a decision under `docs/adr/`, the glossary `GLOSSARY.md`, the `README.md`.

A ticket is not covered when it changes no such text: the build program, the workflow that publishes the site, a stylesheet, or a text that moves here word for word. It runs on `sonnet` as the general table says.

A ticket that does both is covered.

## What runs on Fable

- **The worker** of a covered ticket, at effort `medium`.
- **The fix worker** for a finding against a covered ticket, and **the wave's wording worker**, at `medium`.
- **Both reviews** of a wave that holds at least one covered ticket, at `low`. A wave that holds none reviews on `opus`.

A covered ticket that parks restarts on Fable. The plan, the wave sessions, the accept link, triage and the finish stay on the models the general table names.

## What the plan writes

Per ticket in `plan.md`: covered or not, and the sentence of the ticket that decided it. Per wave: the model its reviews start on.
