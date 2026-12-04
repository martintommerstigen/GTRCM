# GTRCM: først virksom sammensetning, deretter operative «ting»

**Selje Rolf · 27. oktober 2026 · REP/DER/DEM/NEG/OPEN, ikke GEN**

Dette er en MATEMATISK mulig bro til Martins P3/P4: Forskjell/relasjonering før forhåndsdefinerte relata. Den bruker kjent semigruppeteori/Karoubi- eller Cauchy-komplettering; ingen påstand om ny matematikk og heller ikke et ontisk bevis på at naturen er en semigruppe.

## Fra prosesser til roller

La S være en samling allerede representerbare **virksomme prosesser** med en assosiativ sammensetningsoperasjon \(\circ\). Et globalt identitetselement kreves ikke. Dette er en ekstra *REP*-antakelse, ikke pre-differensiert atomos. En prosess e som stabiliserer ved gjentakelse tilfredsstiller \(e^2=e\) og kalles idempotent.

Vi kan definere en operativ rolle ved e og overganger mellom slike roller ved

\[
\operatorname{Hom}(e,f)=\{a\in S\;:\; f\circ a\circ e=a\}.
\]

Da fungerer **e selv** som identitet til rollen e, og enhver komponert overgang \(b\circ a\), når \(a:e\to f\) og \(b:f\to g\), er en lovlig overgang fra e til g:

\[
g(ba)e=(gb)(ae)=ba.
\]

Dette er en standard kategori-konstruksjon (Cauchy completion / Karoubi envelope). På denne måten *behøver ikke de operative rollene være forhåndsgitte som separate objektnavn*. De finnes som strukturelle konsekvenser av sammensetningsmulighetene. Det beviser ikke subjektivering eller at ontisk virksomhet er endelig differensiert.

## Greg: ingen ferdig rolleliste i generatoren

Velg for kontroll en **allerede differensiert** 3-tilstands REP, og tre konkrete prosesser på den: en tresyklus, en transposisjon, og en 2-rang projeksjon. Ikke begynn med en liste over de 10 operative rollene som skal finnes. Lukk under fysisk representert sammensetning.

Uttømmende resultat:
- **27** forskjellige sammensatte transformasjoner, altså alle 3³ mulige endofunksjoner.
- **10** idempotente stabiliseringsroller: 3 med bildestørrelse 1, 6 med størrelse 2, 1 med størrelse 3.
- Alle **100** par av roller har den eksakte morfismemengden \(|\mathrm{Hom}(e,f)|=\operatorname{rank}(f)^{\operatorname{rank}(e)}\).
- Alle **1000** rolletriplene er kontrollert for lovlig komposisjon av ALLE relevante morfismepar; hver rolles e fungerer som sin identitetsoperasjon.
- Selv den fulle identitetsoperasjonen oppstod ved sammensetning (tresyklusens tredje potens), og var ikke blant de tre generatorene.

Dette er en matematisk DER i *den valgte* transformasjonssemigruppen og uttømmende DEM, ikke en GTRCM-GEN av fysiske objekter.

### Bevis for antall overganger

Hvis e projiserer tre grunnverdier til sin billedmengde E på k verdier, og f projiserer til billedmengde F med l verdier, bestemmes \(a=f a e\) ved en fri funksjon E→F. Antallet er derfor \(l^k\), siden utfall utenfor E må følge e, og utfall utenfor F ikke kan være sluttverdier. Dette er uavhengig av om e/f symboliserer mennesker, fysiske målere eller andre tolkninger.

## Reversibel helhet, irreversibel effektiv rolle

Den valgte idempotente prosessen \(q=(0,1,1)\) slår sammen to effektive inngangsverdier. Alene er q ikke invertibel. Men med et **fysisk preparert** tredelt omgivelsesregister E=0 kan den virkes som del av en inverterbar helhetsoperasjon:

\[
(x,0)\mapsto(q(x),x).
\]

De tre inngangene får tre ulike fulle utganger. Resten av 9-tilstandsrommets mapping kan kompletteres til en full bijeksjon (eksakt sjekket). Det som **for delsystemet** ser ut som glemt/utvisket forskjell, finnes som en **nåværende virksom del** av omgivelsen. For å få et nytt blankt omgivelsesregister etterpå må den nødvendige reparasjon og kapasitet regnes.

Dette er kjent reversibel beregning (Bennett 1973), ikke et nytt ontisk fortidsbegrep og ikke en termodynamisk energilov.

## Viktig begrensning: et skjult startpunkt gjenstår

Generatorene er representert som 3-verdi-funksjoner. Dermed har jeg allerede importert tre forskjellige mikroverdier og et domene hvor operasjonene virker. Jeg har vist at vi kan **rekonstruere stabile operative objektsroller fra prosessene uten å skrive rollene inn på forhånd**, men IKKE at vi har utledet selve forutsetningen om differensierte mikroverdier fra noe pre-differensiert.

Dette er likevel en strengere og mer praktisk matematisk konstruksjon enn en figur med «forskjell → objekt»: idempotenter, tilgjengelig overgang, identitet og kapasitet kan faktisk beregnes og motbevises.

Det neste store spørsmålet er hvilke komposisjonsregler og hvilke fysiske restriksjoner som **må** realiseres, og hvordan et instrument/individ som er del av disse prosessene kan få tilgang til dem uten å introdusere referanser eller målestokker gratis.

Kilder: [GTRCM-kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md); [Karoubi/Cauchy for semigroups](https://dspace.ut.ee/server/api/core/bitstreams/bcd41b8d-f397-4215-bfd6-65b310a593bc/content); [Bennett 1973](https://doi.org/10.1147/rd.176.0525); [Inger Lise megsk](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_megsk_embedded_observer_instrument_relational_access.md).

Reproduser: `process_idempotent_roles.py`; output `process_idempotent_roles_results.json`. Greg RTX 5060 Ti (koden bruker nøyaktig Python-heltallsalgebra, ikke GPU).

**Bevar pilene. Ingen ontisk objektlås, ingen gratis observatør, ingen ufortjent «full teori».**
