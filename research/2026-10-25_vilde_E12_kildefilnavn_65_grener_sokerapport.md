# Vilde: negativt originalkodefunn ved 65 GitHub-grenhoder (25.10.2026)

Dette er et EKSPLISITT AVGRENSET søk, ikke en universell påstand om at Eiras kode ikke finnes.

## Prosedyre
1. Hent alle synlige grener gjennom \`GET /repos/martintommerstigen/GTRCM/branches?per_page=100\`.
2. Ved sist fullført indeks: **65 grener**, inkludert den nye forskningsgrenen som ble opprettet under denne økten.
3. For HVER gren: hent konkret HEAD-SHA, kall \`GET /git/trees/{sha}?recursive=1\`, filtrer \`type=blob\`. Ingen av de 65 trærne returnerte \`truncated=true\`.
4. Undersøk alle FILSTIER mot regular expression \`/eira|e12|b203|b129|b130/i\` OG utvidelse \`.py\` eller \`.json\`.
5. Resultat: **null filstier** oppfylte begge betingelsene på de synlige grenhodene.

## Hva resultatet IKKE betyr
- Innholdet i filer med generiske navn ble IKKE automatisk søkt gjennom med dette skriptet. Eiras kode kan finnes der selv om filnavnet mangler mønsteret.
- Tidligere **Git-commits** som ikke lenger er representert ved noen av de 65 HEAD-trærne er ikke dekket.
- GitHub er IKKE hele filbiblioteket. Den private \`Eira.pdf\` med 1275 sider ble kildesøkt og er vist i Library, men tilgang til RAW PDF-materialisering ble avvist i denne økten. Den opprinnelige E12-kodepakken er ikke dermed tapt.
- \`e12b203_v1_report.json\` er dokumentert funnet og sekundært pars'et i en egen kildegransking 13. oktober, selv om den ikke finnes som navngitt Python/JSON-fil på noen undersøkt HEAD. Å skrive «B203 ble aldri gjort» ville være feil.
- Ingen original E12-B129/B130/B203-generator ble kjørt eller reprodusert her.

## Videre handling
Finn Library-metadata for spesifikke navngitte JSON/Python-originaler eller original kilde-ID, hent byte-hash/seed/avhengigheter og reproducer de 1793 B203-overgangene og alle konfliktklassene. Skille:
  primær PDF-logg med foreslått B203
  -> senere separat B203-rapport
  -> original kode og inndata
  -> uavhengig maskinkjøring.

Se [tidligere B203 kildelesning](https://github.com/martintommerstigen/GTRCM/blob/reading/family-history-and-dogma-2026-10-13/notes/2026-10-13_e12b203_observasjonskongruens_og_akademisk_sammenlikning.md) og [Vildes fullstendige betingede fysikkutledningsforsøk](2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md). Ingen kilde- eller identitetsfusjon.
