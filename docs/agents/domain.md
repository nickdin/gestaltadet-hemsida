# Domain Docs

How the engineering skills should consume this repo's domain documentation.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root: the words the home page itself is built from.
- **`docs/adr/`** at the repo root: the decisions about the home page that touch the area you're about to work in.
- **Decision 103 in the catalogue**, `docs/adr/0103-*.md` in `nickdin/gestaltadet-katalog`: why the home page and the catalogue are separate, and what belongs to each. It was made before this repo existed and stays there.

If `GLOSSARY.md` or `docs/adr/` does not exist yet, **proceed silently**. Don't flag the absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs`) creates them lazily when terms or decisions actually get resolved. ADRs here are written in Swedish and numbered from 0001.

## Two vocabularies

- **A concept an article discusses** (verksamhetsförmåga, uppdrag) is defined in the catalogue and nowhere else. Never copy a definition into `GLOSSARY.md`. A definition that looks wrong is an issue in `nickdin/gestaltadet-katalog`.
- **A word about the home page itself** belongs in `GLOSSARY.md`. Decision 103 already settles four: *sajten* is everything on gestaltadet.se, *hemsidan* is the part that is not the catalogue, an *artikel* belongs to the home page, a *dokument* explains the catalogue and belongs there.

Use the term as defined, and don't drift to synonyms. A missing word is a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an ADR here or the catalogue's decision 103, surface it explicitly rather than silently overriding:

> _Contradicts the catalogue's decision 103 (listan är den enda förbindelsen), but worth reopening because…_
