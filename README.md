# gestaltadet-hemsida

Hemsidan på [gestaltadet.se](https://gestaltadet.se/): första sidan, artiklarna och sidan Om mig. Begreppskatalogen under `/katalog/` är en del av samma sajt men har ett eget repo, [gestaltadet-katalog](https://github.com/nickdin/gestaltadet-katalog).

Repot är nytt. Artiklarna ligger kvar i katalogen tills hemsidan kan ta emot dem; ärendena här säger vad som återstår.

## Vad som hör hit

- **Artiklarna.** En artikel resonerar om ett ämne och bygger på katalogens begrepp. En text som förklarar själva katalogen är ett dokument och hör till katalogen.
- **Första sidan**, med artiklarna, och sidan **Om mig**, med avsnittet Kontakt.
- **Den grafiska profilen**: färger, typsnitt och stilmallen. Katalogen lånar utseendet härifrån.
- **Sajtens meny**: Artiklar, Katalog och Om mig.

## Hur hemsidan hänger ihop med katalogen

Katalogen publicerar en lista över sina begrepp med adress. Hemsidan läser listan och gör varje term i en artikel till en länk till begreppets sida. Listan är den enda förbindelsen. Bygget faller på en länk till ett begrepp som inte finns i listan, så att en artikel inte kan peka på ett begrepp som bytt namn eller dragits tillbaka.

Programmet som bygger katalogens sidor, interlingua, vet inte att hemsidan finns.

## Regler för texterna

- **Svenska och klarspråk.** Det viktigaste först, ett ämne per stycke, en tanke per mening.
- **Varje text säger vem som skrivit den.** En text har ett av fyra lägen: skriven av Nicklas; skriven av Nicklas, redigerad av AI och godkänd; skriven av AI, granskad och godkänd av Nicklas; skriven av AI, inte granskad. En text bär en märkning för hela texten.
- **Ingen verklig organisation i en artikel.** Exemplen hämtas ur katalogens två påhittade organisationer, Myndigheten för föreningsstöd och bostadsbolaget. Sidan Om mig är undantaget.

## Licens

Innehållet har licensen [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.sv). Använd och bygg vidare, med GestaltaDet och Nicklas Grandin som källa.
