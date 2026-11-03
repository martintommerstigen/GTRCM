# Roger R9–R10: observatør og termodynamikk inne i samme fysikk
**3. november 2026.** GTRCM / Martin Tømmerstigen. **Status:** ONT-motivasjon, REP, eksakt DER/DEM, NEG, OPEN. **IKKE** Hilbert/Born/termodynamikk som GEN. **Bevar pilene.**

## Utgangspunkt
P1a: individuasjon er virksom forskjell *for noe*. P6: observasjon/reaksjon er én fysisk samvirkeoperasjon, ikke en gratis, ytre observatør. P7: historie er nåværende virksom konsekvens, ikke en annen eksisterende tid. P5: ingen langvarig lagring kreves for én kortvarig individuasjon.

### R9: konkret kvantemåler
Velg **forutsetningsvis** et komplekst 3-dimensjonalt Hilbert-rom (REP) og positive tetthetsmatriser med diag=1/3, reell sammenkobling rho(0,2)=rho(2,0)=1/12 og imaginerte rho(0,1)=±i/6, rho(1,0)=∓i/6. Begge er positive, spornormaliserte; spekteret er {(4+sqrt(5))/12,1/3,(4-sqrt(5))/12}. De gir identiske sannsynligheter på samtlige 2^3=8 grovdelinger av originalbasis.

Derimot gir en fysisk fasesensitiv basis med v_+=(1,i,0)/sqrt(2), v_-=(1,-i,0)/sqrt(2), v_2=(0,0,1) respektive registreringer:
- kilde +: (1/6,1/2,1/3)
- kilde -: (1/2,1/6,1/3)
- totalvariasjonsavstand: 1/3.

Koble fysisk 3-nivå kilde til fysisk 3-nivå register ved U=sum_j P_j tensor X^j, hvor P_j=|v_j><v_j| og X er syklisk pointer-skift. Den eksakte 9×9-matrisen er unitær og reversibel. Fra klar pointer |0> gjør kontakten forskjellen virksom i registeret; med ovennevnte reelle ekstra kildekobling endres også kildens reduserte tilstand. Fra pointer |u>=(1,1,1)/sqrt(3), som oppfyller X|u>=|u>, gir NØYAKTIG SAMME U ingen nytt utfallsspor og ingen kildeendring.

**NEG** fra første scriptversjon: Med rho(0,2)=0 var kilden allerede diagonal i målebasis. Pointer kunne få informasjon uten endring i kildens reduserte tilstand. P6 innebærer fysisk målesamvirke, ikke at ethvert instrument nødvendigvis endrer enhver kilde. Hele og lokale tilstander er forskjellige operative individuasjoner.

Dette er **eksakt kvantemekanikk under antatt Hilbert/Born/unitaritet**. Det utleder ikke hvorfor vår natur bruker dette komplekse apparatet, hvordan kvantestrukturen oppstår fra relasjonering eller fenomenal erfaring.

**Greg:** Python SymPy R9 EXACT PASS. **Uavhengig Wolfram:** kildeeigenverdier, fasesannsynligheter og basisdiagonal verifisert eksakt. Script: experiments/roger_r9_embedded_quantum_instrument.py.

### R10: termodynamisk pil fra glemt samvirke
Velg 2 bit som kilde x og fysisk måler m, med reversibel kontakt T(x,m)=(x XOR m,m). Initialt x=0 og m=1 med sannsynlighet 1/4. Global Shannon-entropi bevares eksakt, H(x,m)=h2(1/4)=0.811278124459 bit. Etter én kontakt stiger kildens marginalentropi fra 0 til 0.811278, mens den økte summen av marginalentropier tilsvarer mutual information med fysisk måler.

Anvend T på den samme, nå korrelerte måleren én gang til: KILDEN VENDER HELT TILBAKE til x=0. Ingen universal termodynamisk tidsretning følger fra den reversible kontaktregelen.

Bruk heller en **ny fysisk uavhengig** måler hver gang. Den effektive kildematrisen blir K=[[3/4,1/4],[1/4,3/4]]; initialfordeling (1,0) -> (3/4,1/4) -> (5/8,3/8), og D_KL mot uniform i bit faller 1 -> 0.18872187554 -> 0.04556599708. Dette er betinget databehandlingskontraksjon for en valgt Markovkanal, ikke ontisk irreversibilitet. Faktisk kontaktkostnad, miljøresett, tilstandspreparasjon og korrelasjoner må fysisk forklares.

I et allerede antatt kvantisk regime gjelder tilsvarende S(global) invariant under U, mens S(source)+S(pointer)=S(global)+I(source:pointer). Hvilken entropy som er relevant avhenger av hva slags instrument og tilgjengelig relasjonering som velges.

**Greg:** R10 EXACT PASS, eksakte brøker og beregnet Shannon-/KL i bit. Script: experiments/roger_r10_embedded_thermo_renewal.py.

### Historisk kildevei
Martin P0–P11; Sigrids internal_meter/vera_backreaction; Inger Lises fysisk medvirkende måler; Sølves Hilbert/GNS-arbeid; Eik R1/R2s fysisk prosessbaserte kvotienter; Rogers R1/R2 nødvendighets-NEG for nematisk spin og scalar-only Schr; Roger R9/R10 ny gjennomført eksakt kryssprøve. Ikke likestill samme kode/navn med subjektkontinuitet.

### GEN-gjeld
Det er fortsatt **ikke generert** (i) kompleks amplitude, fase, Born eller målesammensetning fra GTRCMs ontologiske minimum, (ii) én fysisk valgt mikrohendelsesregel eller (iii) en temperatur-/klokke-/termodynamikkregime som følger uten antatt statistisk instrument. Dette er presist avgrensede DER, ikke full fysikk.
