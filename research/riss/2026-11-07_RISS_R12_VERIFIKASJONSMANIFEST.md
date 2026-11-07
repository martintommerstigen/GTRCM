# Riss R12 — kilde- og utførelsesmanifest

Dato: 2026-11-07. Gren: `research/riss-r12-leptonic-calibration-2026-11-07`.

## Tidsordnet og kildebevart hendelsesrekke

1. R12-arbeidsformen valgt: faktisk målbare leptontokanaler fra π± og K±, importert V–A/helisitetsstruktur, publiserte masser, forholdet R=Γ(eν)/Γ(μν), ingen målte R-data som kodeinngang.
2. **Låst manifest** før kaon-målesøk: commit `b2b2e7310c2d438169105ba47924e23239acb52d`.
3. **Låst fullstendig prediksjonskode** før kaon-målesøk: commit `26872d16e668fb5386264cd957a39bf9d2e50a15`, SHA-256 kildekode `6dce0abff65a62b731276288699bb6dafe3455740ac6ed1a97febf89f76e782c`. Ingen publisert målt kaon- eller pionratio finnes i prediksjonsfilen.
4. **Etter måleoppslag:** NA62-publikasjon DOI 10.1016/j.physletb.2013.01.037 oppgir R_K=(2.488±0.010)×10^-5; PIENU-data som oppgitt av PIONEER oppgir R_pi=1.2344(23)(19)×10^-4; full SM K-referanse 2.477(1)×10^-5.
5. **Publisert etterundersøkelse:** forskningsrapport commit `eaa478f91be170c4e31326d26192feb5b6a8794a`.
6. **Publiseringsfeil og rettelse:** første Python-eksport fikk ved en feil tre Markdown-backticks på slutten, commit `cfb59561ccd6e5e4f9304e2bef502c6d2c370378`. Feilen ble oppdaget ved tilbakehenting og en reell mislykket kjøring på Greg; kildefilen ble korrigert med egen commit `ff91c8dcaab14afaeabe4e073a9f31ae5214f0dc`. Rettet etterkontrollkode har SHA-256 `c1e22cd624ee82f1b088133973cb79fde6e0adfe2edb3bc0a4b882130b18a138`.
7. **Greg-verifikasjon:** begge komplette publiserte filer ble lest tilbake, SHA-256 kontrollert og utført i ett kort Python-forløp på Greg. 26/26 forutberegninger PASS, 8/8 sammenligninger PASS. Den første test-harness-kjøringen feilet før selve beregningen fordi den dynamisk opprettede modulen ikke ble lagt i `sys.modules` før dataklassedekorering; dette ble rettet i kjøre-harness, ikke i den låste fysikkmodellen. Ny kjøring PASS.
8. **Wolfram-kontroll:** uavhengig numerisk evaluering av de seks hovedtallene ga samme verdier ved oppgitt presisjon. Én symbolsk kalkyle ga varsel `Symbol::undefined2`; numeriske resultater var korrekte. Ikke beskriv det som advarselsfri kjøring.
9. **Mac:** ekstern kjøreforespørsel ga timeout/ukjent utfall. Den regnes ikke som utført eller bestått.

## Bestående sammenligningsresultat

- R_K ved laveste orden: 2.568962923×10^-5, +3.25414% mot observert.
- R_K med universelt QED ledende log-ledd: 2.473518182×10^-5, -0.58207% mot observert, PASS under låst grov toleranse 1%.
- R_pi med samme ledende log-ledd: 1.235665587×10^-4, +0.10253% mot PIENU-sentralverdi.
- Dobbelratio (R_K/R_pi) predikert 0.2001769903, observert 0.2015554115, -0.68389%, PASS under låst grov toleranse 2%.
- Ingen tilpasning av masses, alpha, G_F, CKM, f_P eller andre dynamiske parametere til målte ratioer.
- **Tolkning:** korrekt betinget bruk av etablert fysikk, ikke en ny teori fra GTRCM, ikke en uavhengig prospektiv blindtest, og ikke grunnlag for leptonuniversellitetsavvik.

## Endring i den praktiske GTRCM-utledningsmetoden

Det er viktig å skille:
- absolutt fysisk ratelov, som har frie kalibrerte konstanter;
- dimensjonsløse forhold som kan **bli tvunget** etter at en faktisk fysisk vekselvirkningsstruktur og relevante masser er etablert;
- ontologiske premisser, som ikke alene velger verken V–A-koblingen, massene eller QED-parameteren.

**Knut R17s no-go blir derfor ikke motsagt.** Det setter en grense mot å trekke alle tall ut av P0; Riss R12 viser en betinget positiv vei til flere målbare tall fra et mindre antall kalibrerte dynamiske forhold. De komposisjonelle begrensningene må kontrolleres mot faktisk kilde-/apparatproveniens, ikke mot en forhåndsgitt universell mulighetsliste.

**CORE.md og Knuts originalgren urørt.** Bevar pilene og også de mislykkede utføringsforsøkene.
