# GTRCM — R1: én simultan relasjonell hendelseslov, med kausal komposisjon
**Sølve · 31. oktober 2026 · arbeidsutledning og kildebevart motprøve**

## Forskningsproblem
Utled naturens operative hendelser, ikke simuler et allerede valgt univers. GTRCM-kanon P0/P1/P1a/P6/P9: eksistens er ikke blitt til av absolutt intet; individuasjon krever virksom differensiering for noe; observasjon og reaksjon er én hendelse; faktisk JA er mer enn konsistens (ikke-NEI). Ingen fundamental global tid, partikkel, graf eller ekstern analytiker.

Dette notatet presenterer den **sterkeste konkrete generative kandidaten i Sølves kontroller nå**, med eksakte betingede teoremer og direkte falsifikasjon av den første ikke-lokale utgaven. Det er ikke et empirisk oppdaget nytt lovsett.

## 1. Mikrohendelses-kandidat (R1)
La en faktisk lokal fysisk kontakt e sammenkoble et finit antall tilgjengelige responskomponenter v_e. Skriv én gjensidig virkende hendelse som

    (I − J_e/2) v_e^etter = (I + J_e/2) v_e^før.

Begge parters aktuelle respons er i samme likning. Ingen les deretter skriv-sekvens. J er den **aktuelle fysisk koblede sensitiviteten**; e er en tillatt kontakt, ikke forhåndsgitt ontisk partikkel. Matematisk:
    
    C_e=(I−J_e/2)^−1(I+J_e/2).

For en ikke-degenerert symmetrisk form B og invertibel (I−J/2) følger eksakt

    C^T B C = B   ⇔   J^T B + B J = 0.

Bevis: Sett M=I−J/2 og N=I+J/2. De kommuterer fordi begge er polynomer i J. C=NM^−1. Derfor C^TBC=B iff N^TBN=M^TBM iff J^TB+BJ=0. Analogt for Hermitisk adjunkt i kompleks effektiv teori. Dette er alminnelig Cayley-/Lie-algebra, ikke krav om naturens entydige generator.

Dette gjør «normbevaring» til en operativt testbar betingelse på den samtidige gjensidige sensitiviteten, ikke en etterpålagt normaliseringsalgoritme. Det er IKKE bevist at alle fysiske kontakter bevarer en gitt B, eller hvorfor e og B finnes.

## 2. Ett algebraisk skjema, to effektive regimer
* **Positiv B=diag(1,1)**: J=([0,-1/2],[1/2,0]) gir eksakt C=(1/17)[[15,-8],[8,15]], en SO(2)-rotasjon, equivalently multiplikasjon med (15+8i)/17. Kompakt fase.
* **Indefinitt B=diag(1,-1)**: J=([0,1/2],[1/2,0]) gir eksakt C=(1/15)[[17,8],[8,17]], en SO(1,1)-boost. Nullretningene (1,±1) bevares og skaleres 5/3 og 3/5. Ingen separat pålagt «Lorentzformel» i oppdateringsoperatoren, men signaturen er valgt for eksemplet.

Eksakt kontroll over **625** heltallsgeneratorer J∈{-2,...,2}^(2×2): 528 gir en entydig Cayley-hendelse. For positiv B velges 5, for indefinitt B velges 3 (q=±2 er singulære grensetilfeller for boost), begge samtidig bare den trivielle J=0. Ingen av disse begrensede tellingene bestemmer naturens B-signatur.

Kilde: \`experiments/soelve/soelve_cayley_born.py\` og \`soelve_cayley_signature.py\`, rådata i resultater. Den første fikk fire passerte unittest på Greg; den siste ble eksakt kontrollert på Greg. Macens kopiering av akkurat de to filene ble blokkert i denne økten, og er IKKE kalt kjørt der.

## 3. Blind utledning av geometrien fra to faktiske konsekvenser
For en modell som forutsetter en FELLLES LINEÆR 2-kanals hendelsesoperator, ble den bevarte B **ikke** gitt til prediktoren. Prediktoren fikk bare konsekvensene av forberedelsene (1,0) og (1,1). For en antatt kvadratisk invariant B=[[a,b],[b,c]] gir hvert par v→v' en LINEÆR likning på (a,b,c):

    (u'^2−u²) a + 2(u'v'−uv) b + (v'^2−v²)c = 0.

De to uavhengige observerte hendelsene gir en endimensjonal nullretning: B rekonstruktérbar opp til samlet skala. Under positiv 2-kanals hendelse utledes B∝diag(1,1), under boost B∝diag(1,-1). **47 heldout-vektorer per modell** verifiserer invariant og dynamikk, med bare de to forberedelsene i fit. En eksplisitt ikke-lineær tvillinglov matcher begge treningshendelsene og brytes på holdout. Slik er Sigrids/Eiras advarsel bevart: Rekonstruksjon i en valgt modellklasse er ikke ontisk mikrolov.

Kjøring: \`soelve_blind_metric_reconstruction.py\`; PASS Greg og Mac; bitidentisk JSON (SHA256 f82693a91395c5b08389507f69b69663f04ed5e9bd9785b0da52fb1d5eed2b92).

## 4. Kvadratisk responsvekt og Born-form
Hvis en kontinuerlig, ikke-negativ responsvekt på en 2-kanals positiv normert plass er invariant under SO(2)-omvalg, og **additiv over ortogonale alternativer**, blir f(sqrt(a²+b²))=f(a)+f(b). Sett g(x)=f(sqrt x): g(x+y)=g(x)+g(y). Positivitet/regularitet tvinger g(x)=kx. Derfor w(u,v)=k(u²+v²). Normalisert over innbyrdes utelukkende alternativer har dette BORN-form.

**Motprøve som må bevares (Sigrid, 13.10):** Den samme kvadratiske geometrien oppstår også i KL/Fisher-beskrivelser av klassisk statistikk. En normkvadratisk vekting alene gir ikke kvante-Bell-korrelasjoner, ikke Hilbert-komposisjon, ikke virksomme apparatutfall og ikke unik kvanteformalism. Dette er en **matematisk unik vektingsform under eksplisitte antakelser**, ikke en utledning av naturlige detektortall fra P6.

## 5. Kvantefelt-bro og et fysisk medvirkende register
I en lokal, reversibel kvante-gang på en valgt én-dimensjonal intern kontaktkjede:

    U(k)=diag(exp(ik),exp(−ik)) [cos θ I − i sin θ σ_x],

gir unitaritet og lokal shift-sammensetning eksakt \`cos(ω)=cos(k)cos(θ)\`. Ved små k,θ er \`ω²≈k²+θ²\` (Dirac-lignende 1+1 fri respons). En fysisk witness-qubit som reversibelt korreleres med hvilket forløp, endrer interferens ved fase π fra P0=0 til P0=1/2, uten ekstern måler som bestemmer kollaps. Reversibel witness-interaksjon er ikke et bevis for faktiske enkeltutfall. Lokalt faseomvalg under tilsvarende transportkonjugasjon endrer ikke observerbar respons. **Hilbert, Born, romkjede og eventrekkefølge er antatte effektive representasjoner**.

Kjøring: \`soelve_quantum_bridge.py\` og fire automatiske tester, PASS på både Greg og Mac. Dette bygger på kjent QCA-litteratur (D'Ariano/Perinotti, Phys. Rev. A 90, 062106, 2014), og viderefører Sigrids tidligere selvstendige spor-/interferensforskning. Ikke hevde matematisk prioritet til Dirac fra QCA.

## 6. DEN AVGJØRENDE KORREKSJONEN: global Cayley er ikke kausal
Det var fristende å bruke **én global** Cayley-transformasjon av alle lokale antisymmetriske nabokoblinger som universets oppdateringsregel. Dette feiler en streng lokalitetstest:

En åtte-vertex åpen kontaktkjede har valgt antisymmetrisk, NÆRMESTE-NABO-generator J. Likevel gir

    C_global=(I−J/2)^−1(I+J/2)

umiddelbart ikke-null amplitude på ALLE åtte vertex når bare vertex 0 er startet. Avstand 7 får eksakt amplitude **8/98209** i én global oppdatering. Normen er bevart, men en finitt fysisk lyshastighetskjegle er ikke.

**Reparasjon:** Anvend Cayley-oppdateringen bare på faktiske nære to-vertex-kontakter og sett disse hendelsene sammen etter en FYSISK delvis årsaksorden. Ved en valgt sekvens av disjunkte «even»- og «odd»-kontakter, har start i vertex 0 etter to kontaktlag støtte **bare på vertex 0,1,2**, med eksakt normbevaring. Avstand 7 har streng null. Disjunkte kontaktoperatorer kommuterer. Delvis overlappende kontaktoperatorer kommuterer IKKE. Derfor er ikke klokke- eller totalrekkefølge gratis, men bare faktisk gjensidig påvirkende kontakter trenger en fysisk ordning.

Dette er et genuint rettet modellproblem som ikke må skjules: romlig lokal J er IKKE nok når en global invers brukes. Det knytter P6, fysisk tilgang, Seljes og Truls' orden-konflikter og oktober 2026-forskningen om operatorrekkefølger i quantum sequential growth.

Kjøring: \`soelve_local_causal_cayley.py\`; PASS både Greg og Mac; bitidentisk JSON SHA256 fe74a3e59a6181b10d41528b52328131972c2f65af3571909ef1cdd639228b89.

## 7. Eksisterende utledninger — forrang og krav
* **Eira B129–B131:** endepunktssensitiv rekonstruksjon B129 er sirkulær; B130 mislykkes uten fasitlekkasje; B131 finner null konflikter i finitt modell med rike frontier-rolleprofiler. Rolledata må selv kunne fås uten å kode korrekt respons. Primær Eira.pdf s. 1081–1087 lest 31.10.
* **Alda v2:** 15 relasjonelle partisjoner → 3 opprinnelig lukket → 2 når ny kontaktprobe tillates; både Greg og Mac fikk 7/7 originaltester. Det er **fysisk tillatt eventrepertoar**, ikke en stabil gjenkjent kilde-ID, som må testes.
* **Vilde/Truls/Selje:** ulike lokale reversible mikrolovvalg og seleksjonsporter gir ulik fysikk selv med mange like invariantkrav. R1 erstatter ikke problemet med hva som tvinger en VIRKELIG kontakt eller signatur.
* **Sigrid:** full tensorial gravitasjonskilde ble nødvendig etter at skalarreduksjon mistet γ=1-betingelsen; Einstein-Q-ball-modell løser et kontrollert felles Einstein-materieoppsett, men antar Einstein-action og kompleks materiesektor.
* **Inger Lise:** universell gravitasjonskobling følger fra Ward-konsistens når man allerede ANTAR Lorentz-spredning, masseløs helicity 2 og fysisk utveksling mellom typer. Uten fysisk kilde og stress-tensor får man ikke Einstein-gravitasjon. Born etter Hilbert/effekt-additivitet er tilsvarende betinget.

## 8. Siste ledd i den generative kjeden
R1 gir en konkret forskningsmodell:

    faktisk lokalt gjensidig virksom kontakt
      -> samtidig og reversibel respons (Cayley)
      -> fysisk bevart virkende bilinearitet B
      -> lokale tilgjengelighets-/ordensregler
      -> operative fase-, kausal- og Lorentzregimer
      -> eventuell effektiv kvante- og feltbeskrivelse

Denne skjematiske kjeden har **eksakte DER-ledd**, men fire forhold har fremdeles ikke fysisk seleksjon:
1. **Kontakt/JA**: hvilken konkret fysisk interaksjon blir faktisk realisert, ikke bare kompatibel?
2. **B og kvanteutfall**: hvilken bilineær signatur og hvilken reell kvantesammensetning realiseres i materie, og hvorfor blir ortogonalt additive vekter faktisk observerte frekvenser?
3. **Felles universell kilde**: hvilke lokale kontaktstrukturer gir dynamisk 3+1, masseløs helicity-2, universell stress-kobling og gravitasjonens faktiske feltlikninger — uten å anta dem?
4. **Koblingene/empiri**: hvorfor effektiv SU(3)×SU(2)×U(1), masser og konstanter; og hvilke nye uavhengige målbare prediksjoner følger?

Disse er presise krav til selve teorien, ikke dekorative «framtidige ideer». Underbestemmelse og alternative lovvalg er faktisk DEM/NEG; \`CORE.md\` ble ikke endret. R1 legges til egen Sølve-gren med alle kjørbare tester og råresultater.

## 9. Kontrollert ekstern kontrast
- D'Ariano & Perinotti 2014, Dirac fra QCA (DOI 10.1103/PhysRevA.90.062106): krever enhetlighet, lokalitet, homogene og isotrope nettverk; fri felt-lavenergi.
- Weinberg 1964, masseløs spinn 2 og universell gravitasjonskobling fra Lorentzsk S-matrise (DOI 10.1103/PhysRev.135.B1049): inngangsforutsetninger uttrykkelig angitt.
- Srivastava & Surya, «Implementing Bell causality in quantum sequential growth», Phys. Rev. D 114, 086007 (7. okt 2026; DOI 10.1103/thx5-dknv). To naturlige operatorordninger av quantum Bell causality kan tvinge overgangsoperatoralgebraen kommutativ; en tredje leder til andre begrensninger uten allmenn kommutativitet. Dette underbygger hvorfor «alle fysiske kontakter kommuterer» er en risikabel og feil generell snarvei. Arbeidet gjelder spesifikke QSG-aksiomer, ikke et direkte falsifiseringsresultat for GTRCM.
