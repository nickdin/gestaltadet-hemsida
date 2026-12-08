# CLAUDE.md: gestaltadet-hemsida

Hemsidan på gestaltadet.se: första sidan, artiklarna och Om mig. Publik, CC BY 4.0. Begreppskatalogen under `/katalog/` har ett eget repo, `~/Devbox/gestaltadet-katalog`, och dess beslut 103 säger varför de två är skilda. Filen är på svenska eftersom texterna här är svenska.

## Svenska och klarspråk

Texterna och samtalen här är svenska. Varje text skrivs med `klarsprak`-skillen: det viktigaste först, ett ämne per stycke, en tanke per mening, aktören utsatt, samma ord för samma sak.

## Vem som skrivit texten

Nicklas skriver hemsidans texter själv. Varje text bär en märkning för hela texten, i ett av fyra lägen: skriven av Nicklas; skriven av Nicklas, redigerad av AI och godkänd; skriven av AI, granskad och godkänd av Nicklas; skriven av AI, inte granskad.

- Text som Claude skriver är "skriven av AI, inte granskad".
- Nicklas godkänner, en namngiven text i taget. Skriv in godkännandet med datum när han pekat ut texten.
- En ordändring av Claude i en text som Nicklas skrivit eller godkänt ändrar textens läge. Säg det innan du ändrar. Två ändringar behåller läget: att texten flyttas eller får en ändrad länk, och ett exakt byte av ett ord mot ett annat som Nicklas beställt.

## Första utkastet

Nicklas skriver första utkastet. Claude skriver inget utkast till en artikel, första sidan eller Om mig och föreslår ingen lydelse förrän utkastet finns. Sedan prövar Claude utkastet mot exempel och klarspråksreglerna och säger var det brister; den nya lydelsen skriver Nicklas. Undantag gäller bara när Nicklas säger "skriv ändå" om en namngiven text (Nicklas, 2026-12-08, på prov).

## Exemplen kommer ur katalogens två organisationer

Ett exempel i en artikel hämtas ur Myndigheten för föreningsstöd eller bostadsbolaget, de två påhittade organisationerna i katalogens `docs/exempel/`. Lag och allmänna ramverk nämns fritt. Det gäller också commit-meddelanden och ärenden. Sidan Om mig säger var Nicklas arbetat; ingen annan text nämner en verklig arbetsgivare, enhet, system eller internt dokument.

## Termerna länkar till katalogen

En term ur katalogen skrivs `[[C-069 Verksamhetsförmåga|verksamhetsförmåga]]` och blir en länk till begreppets sida. Bygget läser katalogens publicerade lista över begrepp, och den listan är den enda förbindelsen till katalogen. Bygget faller på en länk till ett begrepp som inte finns i listan. Rätta då artikeln efter katalogen: en definition ändras bara i katalogen.

## Agent skills

### Issue tracker

Ärendena bor i GitHub Issues i `nickdin/gestaltadet-hemsida`, publikt, på svenska. Arbete på katalogen går till `nickdin/gestaltadet-katalog` och arbete på programmet som bygger katalogens sidor till `nickdin/interlingua`. Tavlan är https://github.com/users/nickdin/projects/24. Se `docs/agents/issue-tracker.md`.

### Triage labels

Två etiketter per öppet ärende: en typ (`bug`, `enhancement`, `question`) och en status (de fem standardrollerna plus `parked`), samt ämnesetiketten `needs-grilling`. Se `docs/agents/triage-labels.md`.

### Domain docs

Single-context: en `GLOSSARY.md` och en `docs/adr/` i roten, skapade först när de behövs; begreppen definieras bara i katalogen. Se `docs/agents/domain.md`.
