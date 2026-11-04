# Egil R12 — Born, kausal ikke-signalering og fysisk ekvivalens mellom forberedelser

**4. november 2026.**  
**Proveniens:** Martin P0/P1a/P6/P9/P11 → Roger «antibygge» → Egil R7 → denne R12.  
**Status:** REP/DER-kondisjonell/DEM/NEG/OPEN. Ingen GENERASJON av Hilbertrom eller naturens aktualiseringsregel.

## Fysisk kandidat: konsekvenslikhet på tvers av målevalg

Anta som EKSPLICITTE ekstra premisser en sammensatt kvantetilstand

    |Psi_t> = sqrt(t)|0>_A|0>_B + sqrt(1-t)|1>_A|1>_B.

Bob kan velge (Z) eller (X) målebasis. Under vanlig kvantetilstandsgeometri og prosjektiv steering er de tilhørende ensemblefordelingene på Alice:

Z:  |0> med vekt t; |1> med vekt 1-t.

X:  |psi+> og |psi-> med vekt 1/2 hver, der
    |psi±>=sqrt(t)|0> ± sqrt(1-t)|1>.

Begge gir samme reduserte tetthetsoperator på Alice:

    rho_A = diag(t, 1-t).

Hvis Alice er kausalt frakoblet fra Bobs basisvalg, og ingen prepareringsrecord eller annet medium bærer informasjon fra valget, må Alice ikke kunne skille de to B-valgene ved lokal Z-avlesning.

La lokal respons på |psi±> være f(t) uavhengig av fortegn. Z-ensemblet gir P_A(0)=t. X-ensemblet gir P_A(0)=f(t). Kausal ikke-signalering krever derfor

    f(t)=t.

I den gitte Hilbert-kinematikken er dette Borns regel for prosjektormålingen.

## Eksakt moteksempel mot tilsynelatende alternativ

Velg f2(t)=t²/(t²+(1-t)²).

For t=3/4:
- Bobs Z-valg gir Alice P(0)=3/4;
- Bobs X-valg med det antatte standard steering-ensemblet gir Alice P(0)=9/10;
- differansen 3/20 ville være et lokalt observerbart spor av et fjernvalg.

For t=1/4 fås analogt 1/4 mot 1/10, differanse -3/20.

På Greg ble 49 rasjonale t-verdier kontrollert med full Python-kode:
    experiments/egil/egil_r12_steering_no_signalling.py
Status PASS.

## Kritisk begrensning og arvet vitenskap

Dette er IKKE en ubetinget no-signalling-utledning av Born fra GTRCM: Bob-steering, de sannsynlige vektene i de to remote ensemblene, kompleks amplitude-geometri, at Alice og Bob er fysisk adskilt, og tegnblindhet i lokal Z-respons er alle lagt inn. Et radikalt alternativ kunne endre disse reglene sammen, og må da testes fysisk i sin helhet. Hvis fysisk prepareringsproveniens fortsatt er tilgjengelig for Alice, er de to kildeveiene ikke samme operasjonelle tilstand og argumentet må utvides.

Det sterke positive resultatet er mer avgrenset: **Innen en allerede fysisk realisert kvantesammensetning blir Born-regelen nødvendig for å opprettholde et bestemt krav om ikke-signalering og ekvivalente forberedelser**. Det er en genuin betinget bro mellom samindividuasjon, konsistente videreføringer og kjente kvantefakta.

Det er i slekt med eksisterende arbeid om Gleason, sammensetning og qubit:
Fiorentino & Weigert (2026), *Gleason's theorem for a qubit as part of a composite system*, Phys. Rev. A 113 062221, DOI https://doi.org/10.1103/8dyw-6ktq ; og Chiribella, D'Ariano & Perinotti (2011), DOI https://doi.org/10.1103/PhysRevA.84.012311 .
Ingen original matematikksats eller full kvantedynamikk påstås.

## Nytt spørsmål besvart

**Kan GTRCM bare definere «ingen fysisk forskjell» som lik redusert tetthetsoperator?** Ikke ontologisk. Tetthetsoperator er Hilbert-REP. Operativ ekvivalens må inkludere ALLE faktiske tilgjengelige responser, kilder, kostnader, records og samvirker. Lik redusert tetthetsoperator er nok for den vanlige kvante-operasjonen når alle relevante tilgjengelige instrumenter er innen den kvantemekaniske modellen; det er ikke et aksiom før en slik modell er generert.

**Hvor ligger gjenværende fysikk?** Utled fysisk sammensetning, kausal adgang og mål/aktualisering fra GTRCMs virksomhet uten å la Hilbert-vektor, observatøren eller Born-prosentene være gratis startpremisser.

**CORE.md ikke endret. Bevar pilene.**
