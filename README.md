# gestaltadet-hemsida

Hemsidan på [gestaltadet.se](https://gestaltadet.se/): första sidan, artiklarna och sidan Om mig. Begreppskatalogen under `/katalog/` är en del av samma sajt men har ett eget repo, [gestaltadet-katalog](https://github.com/nickdin/gestaltadet-katalog).

## Vad som hör hit

- **Artiklarna.** En artikel resonerar om ett ämne och bygger på katalogens begrepp. En text som förklarar själva katalogen är ett dokument och hör till katalogen.
- **Första sidan**, med artiklarna, och sidan **Om mig**, med avsnittet Kontakt.
- **Den grafiska profilen**: färger, typsnitt och stilmallen. Katalogen lånar utseendet härifrån.
- **Sajtens meny**: Artiklar, Katalog och Om mig.

## Hur hemsidan hänger ihop med katalogen

Katalogen publicerar en lista över sina begrepp med adress. Hemsidan läser listan och gör varje term i en artikel till en länk till begreppets sida. Listan är den enda förbindelsen. Bygget faller på en länk till ett begrepp som inte finns i listan, så att en artikel inte kan peka på ett begrepp som dragits tillbaka.

Programmet som bygger katalogens sidor, interlingua, vet inte att hemsidan finns.

Tills katalogen har den listan ([interlingua #1607](https://github.com/nickdin/interlingua/issues/1607)) läser bygget katalogens `search-index.json`, som har id, termer och adress för varje begrepp som inte är utfasat. En länk godtas när både id:t och termen står där. Ett begrepp som bytt namn stoppar alltså bygget, utom när det gamla namnet står kvar som en av begreppets termer.

## Bygga och publicera

```
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/pytest
.venv/bin/python -m builder _site
```

Det sista kommandot bygger hemsidan i mappen `_site`, mot listan på gestaltadet.se. `--catalogue` läser listan någon annanstans, på en adress eller i en mapp.

- `articles/` har artiklarna. Filnamnet blir adressen: `articles/informationskartlaggning.md` blir `/artiklar/informationskartlaggning/`. En ny fil här är en ny artikel på första sidan.
- `pages/om-mig.md` är sidan Om mig.
- `docs/grafisk-profil.md` och `docs/grafisk-profil.css` är den grafiska profilen.
- `builder/` är byggprogrammet.

Katalogen har kvar sina kopior av artiklarna, Om mig, Kontakt och profilen tills [katalogen #349](https://github.com/nickdin/gestaltadet-katalog/issues/349) är gjort. En ändring görs här.

Arbetsflödet `.github/workflows/publicera.yml` publicerar hela sajten: det skriver ut katalogen under `/katalog/`, bygger hemsidan mot den och lägger ut båda. Ett fel i en artikel stoppar alltså också en ny version av katalogen, och sajten står kvar som den var.

## Regler för texterna

- **Svenska och klarspråk.** Det viktigaste först, ett ämne per stycke, en tanke per mening.
- **Varje text säger vem som skrivit den.** En text har ett av fyra lägen: skriven av Nicklas; skriven av Nicklas, redigerad av AI och godkänd; skriven av AI, granskad och godkänd av Nicklas; skriven av AI, inte granskad. En text bär en märkning för hela texten, överst i filen. En text utan märkning stoppar bygget.

  ```
  ---
  authorship: ai-approved
  approved: 2026-11-24
  ---
  ```

  Lägena heter i filen `owner`, `owner-ai-edited`, `ai-approved` och `ai-unreviewed`. De två i mitten har också dagen för godkännandet.
- **Ingen verklig organisation i en artikel.** Exemplen hämtas ur katalogens två påhittade organisationer, Myndigheten för föreningsstöd och bostadsbolaget. Sidan Om mig är undantaget.

## Licens

Innehållet har licensen [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.sv). Använd och bygg vidare, med GestaltaDet och Nicklas Grandin som källa.
