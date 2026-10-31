# Sølve — En ny sans er ikke nødvendigvis en ny fysisk hendelse
**31.10.2026 · REP/DER/DEM/NEG/OPEN · selvstendig etterprøving**

Forrige resultat: I et valgt GF(2)^16-regime der åtte mulige fireveis-kontakter kan endre fire deltakere i én hendelse, er handlingsrangen 7. Dette gir ni bevarte relasjonspariteter og 512 disjunkte sektorer, hver med 128 tilstander. Se `2026-10-31_FIREFELTS_HENDELSER_OG_BEVARTE_SEKTORER.md`.

Denne gangen ble to forskjellige utvidelser kontrollert. Først la jeg **kun til en ideelt ikke-invasiv målekanal** som kan lese en allerede eksisterende `q_{11}`. Da er handlingsrangen og orbitene uendret: fremdeles 512 sektorer. Dette er en matematisk negativkontroll, ikke en påstand om at faktisk fysisk observasjon kan være reaksjonsløs; GTRCM P6 krever medvirkende observasjon.

Deretter la jeg til én **ny faktisk tillatt felles hendelse** med fire posisjoner `(0,0),(0,1),(0,2),(1,0)`; binær mask `23`. Den er ikke én av de åtte gamle Rook-K4-handlingene; adgangen til denne hendelsen er lagt til som et eget modellpremiss. Den nye masken øker GF(2)-handlingsrangen 7→8. Dermed er de mulige orbitene dobbelt så store, 128→256, og antall atskilte sektorer halveres 512→256.

Det gamle `q`-signaturvektoren endres av det nye eventet på fire av de ni komponentene: `q11,q12,q23,q33`. En åttedimensjonal underfamilie av lineære kombinasjoner av de gamle invariantene er fortsatt bevart. Det betyr ikke at akkurat én av de gamle invariantene kan «strykes» vilkårlig; en riktig ny basis må konstrueres i kjernen til endringens signatur.

Sølves `experiments/soelve/soelve_new_access_vs_event.py` ble kjørt på **Greg og Mac med PASS**, med resultat `experiments/soelve/results/new_access_vs_new_event_results.json`. Endringen er eksakt analytisk GF(2)-linearalgebra; uttømmende koding av alle 65 536 tilstander brukes til å verifisere de gamle signaturklassene.

**Betinget forskningsresultat:** Ny observatøradgang trenger ikke endre realiserbare dynamiske sektorer, men nye virksomt tillatte kontakthendelser kan gjøre det, og kan samtidig bryte en tidligere eksakt bevaringsstruktur. Dette gir en presis begrenset test av *regimeavhengig fysisk bevaring*, uten at energi, masse eller ladning er innført som grunnbegreper.

**Uavklart:** Hvorfor tillates denne nye hendelsen av den reelle fysikken? Hvordan skaper en intern deltakelse selv et nytt samvirke? Kan man generere lokale eventklasser fra asymmetriske virksomhetsbegrensninger uten et ytre universelt valgregelregister? Heller ikke denne prøven løser P9s problem `ikke-NEI ≠ JA`.
