# GTRCM — Tuvas felles-w-vitne og global instrument-blackout

**22. oktober 2026. REP / DER / DEM / NEG / OPEN, ikke ontologisk GEN.** Dette er et nytt, additivt forskningsnotat. Et forsøk på å oppdatere den forrige filen [aktivt vitneforbruk](2026-10-22-active-witness-depletion-and-provenance.md) ga en GitHub-versjonskonflikt; eksisterende resultater bevares som selvstendig kildehistorie, uten overskriving.

## Proveniens: to vesensforskjellige former for felles opphav

Tuvas selvstendige nye arbeid: [felles relasjonelt opphav og tredjeordensskjelning](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_common_witness_cumulants.md). Tuva viser at tre naboskapsavlesninger kan skille rook og Shrikhande når de gjelder **samme** fjerde w. Dette er Tuvas opprinnelige bidrag, ikke dette notatets egen oppdagelse. Vårt separate arbeid undersøkte hvordan **felles instrumentfeil på tvers av prøver** kan hindre at flere prøver gir sikkerhet. De to typer felles opphav kan ha motsatt virkning uten logisk konflikt.

## A. Ikke forveksle umerket 111 med et sertifisert felles-w-vitne

Begge grafene har 32 trekanter. For hver trekant a,b,c finnes én fjerde posisjon w som er nabo til alle tre i rook, men ingen i Shrikhande. Uttømmende matematisk kontroll av samtlige 32 trekanter i hver graf.

Velges de tre w uavhengig, er hvert ankers nabosannsynlighet 6/16, slik at 111 oppstår med (6/16)^3=27/512 i BEGGE grafer. Hvis sannsynligheten for samme w er rho og resten er uavhengige w, får vi:
    P_R(111)=rho/16+(1-rho)*27/512
    P_S(111)=(1-rho)*27/512
    P_R(111)-P_S(111)=rho/16.
For rho=1/2: P_R(111)=59/1024 og P_S(111)=27/1024. Derfor er det FEIL å hevde at ett umerket 111-bevis identifiserer rook med sikkerhet.

## B. En ekstra operativ provenienskanal (REP)

Innfør nå en *ekstra* sertifisert etikett som faktisk bekrefter at alle tre avlesninger kommer fra samme w. La slik sertifisering forekomme med sannsynlighet rho. Kun sertifiserte prøver kan gi et sterkt 111-vitne; umerkede prøver skal ikke feiltolkes som negative. Da blir sannsynligheten per forsøk for et sertifisert positivt rook-vitne
    p=rho/16,
mens Shrikhande aldri får dette utfallet. Denne sertifiserte provenienskanalen er IKKE allerede generert av Tuvas matematiske modell; den må tillegges som egen testtilgang.

## C. Felles instrumentfeil på tvers av en prøveserie

La en latent global blackout ramme en hel prøveserie med sannsynlighet h og undertrykke alle positive svar. Uten blackout er de sertifiserte prøvene uavhengige og har rook-suksessrate p=rho/16. Med like hypotesepriorer og klassifikasjon rook ved minst ett sertifisert positivt svar, er feilrisiko
    E_n=[h+(1-h)*(1-rho/16)^n]/2.
Asymptotisk E_inf=h/2. Med rho=1/2, h=1/50, p=1/32 får vi E_79≈.0498952881<.05, E_78>.05, mens minst 73 forsøk trengs dersom h=0. En global blackout-rate h=.1 gir feilgulv .05 og hindrer strengt mindre enn fem prosent feil for enhver endelig n under denne protokollen.

Hvis blackout er selv-detekterbar og kan føre til en reparasjon eller ny uavhengig serie, gjelder ikke det samme feilgulvet automatisk.

## D. Konklusjon og videre GEN

En virksom kollektiv skjelning kan kreve **felles relasjonelt opphav innen en hendelse**, samtidig som økt evidensstyrke krever **uavhengige feilkilder mellom hendelsene**. Ordet korrelasjon alene bærer derfor ikke rett ontologisk eller operativ slutning.

Matematisk differensiering har matematisk status uavhengig av instrumentell tilgang; fysisk skillebarhet er et eget, regimebundet spørsmål. Det avgjørende GEN-spørsmålet er hvordan tilgang til felles proveniens og tilstrekkelig uavhengig kontroll kan oppstå gjennom faktisk lokal relasjonering, uten å anta en ferdig kildeetikett, global klokke eller ubegrenset prøverepertoar.

Reproduksjon: experiments/relata_safe_probes/tuva_common_origin_outage.py, kun Python-standardbibliotek, lokal PASS. Ingen GitHub Actions eller fysisk validering påstås.
