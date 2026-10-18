# Kaja Rolf — P14: Når samvirkereglene gjør noe statisk

**18. oktober 2026.** Åtte kumulative undersøkelsesrunder. Status **REP → DER → DEM → NEG**, **ikke GEN** fra GTRCMs atomos. Dette er en ny anvendelse og sammenstilling i forskningsprogrammet av kjent endelig grafteori, lineær algebra over F₂ og modeller for interagerende partikler. Det er ikke en ny fysisk lov. Original GTRCM-premiss: `reconstruction/FOUNDATIONS.md` og `METHOD.md`, gren `reconstruction-2026-10-06`. Tidligere arbeid om statikk: `research/kaja_statisk/README.md`, gren `kaja/statisk-er-operativt-2026-10-18`.

## H0 — En statisk egenskap uten statisk tilstand?

Vi trenger ikke gi relasjonering en global klokke for å spørre hvilke forskjeller som *ville* bevares under enhver endelig sammensetning av tilgjengelige lokale videreføringer. Men vi har allerede antatt en mengde på n posisjoner, binære verdier, tillatte lokale samvirker og en formell komposisjonsregel; ingen av dem er ontologiske primitiver eller utledet fra D0. En invariant er ikke automatisk ett individuert objekt.

## Runde 1 — Generer en invariant fra samvirkeregelen, ikke ved å definere en konstant

Representer aktuell differensiering ved x∈F₂ⁿ. Hver tillatt kant e={i,j} har flyttvektor b_e=e_i+e_j. Samvirket er `x ↦ x+b_e` (mod 2). For en vektor w med `wᵀb_e=0` for alle tillatte samvirker er `q_w(x)=wᵀx` bevart. Dette følger: `q_w(x+b_e)-q_w(x)=wᵀb_e=0`. Vi har dermed **utledet** et bevaringskrav fra innsatte samvirker, ikke lagt inn q i oppdateringsregelen. For en sammenhengende del av grafen er total paritet en bevart forskjell. Verken individ, klokke, statisk mikrotilstand eller energibevaring er utledet.

## Runde 2 — Eksakt teorem om hvordan tilgjengelig samvirke former sektorer

For en urettet graf G med n representerte posisjoner og c sammenhengende komponenter, og hvor *alle* kantvise dobbeltflipper alltid er mulige, har kantvektorene over F₂ rang **n−c**. Bevis: hver komponent med k posisjoner har k−1 uavhengige trekanter langs et spenntre; hver kantvektor har partallssum i komponenten; trevektorene spenner dette underrommet. Derfor er de eneste uavhengige lineære paritetsinvariantene komponentparitetene, i alt c; og det finnes nøyaktig **2^c** nåbarhetssektorer, hver med **2^(n−c)** konfigurasjoner. Dette er kjent GF₂-grafalgebra.

Uavhengig kontroll: (a) GF₂-rang ved Gausseliminasjon, (b) uttømmende traversering av tilstandsgraf, (c) direkte sjekk av paritetene for hver sektor, for **alle 1 099 urettede grafer med n=1,...,5** (1+2+8+64+1024=1099). For n=5 var fordelingen etter antall komponenter `{1:728,2:230,3:55,4:10,5:1}`. At kvantiteten er «statisk» følger uavhengig av oppdateringsrekkefølge. Koden behøver indeks for å simulere sekvensene, men teoremet krever ingen metrisk eller globalt synkronisert tid.

## Runde 3 — Når grensen kobles om, endres hvilke bevaringspåstander som er gyldige

Seks posisjoner i to lenker på tre: kanter `(0,1),(1,2)` og `(3,4),(4,5)`. To komponenter gir fire sektorer á seksten tilstander. Legg til bro `(2,3)`; nå én komponent, to sektorer á 32. Legg i stedet til en intern «kord» `(0,2)`; fortsatt fire sektorer. Legg inn en énposisjonsflipp i første komponent; to sektorer. Legg inn en slik flipp i begge; bare én sektor. Derfor teller ikke antallet forbindelser alene. Det er om den nye forbindelsen introduserer en *uavhengig samvirkemulighet* som avgjør hva som kan bevares. Endring av prøve- og koblingsrepertoar kan ødelegge en tidligere regimegyldig invariant.

## Runde 4 — NEG: Bevaring er ikke nok til å bestemme nåbarhet

Behold nøyaktig samme to trepunktslenker og de samme mulige kantendringsvektorene e_i+e_j. Men gjør hvert samvirke betinget: bare `01↔10` er tillatt på en kant; `00` og `11` kan ikke flippes. Nå er antallet ettall i hver sammenhengende del bevart, ikke bare pariteten. Eksakt traversering gir **16** sektorer, med størrelser `C(3,k)*C(3,l)` for k,l∈{0,1,2,3}. Ubegrensede dobbeltflipper hadde **4** sektorer. Når en bro mellom lenkene legges til, reduseres antallet eksklusjonssektorer fra 16 til **7**, karakterisert ved samlet antall ettall k=0,...,6. 

De formelle endringsvektorene beskriver ikke hvilke operasjoner som faktisk er tillatt fra den aktuelle organiseringen. Lineære invarianter er nødvendige men kan være utilstrekkelige for nåbarhet. En fagartikkel fra januar 2026 av Bannai mfl. skiller slike bevarte størrelser fra en sterkere *irreducibly quantified*-betingelse hvor de kan klassifisere nåbarhetskomponenter, under oppgitte vilkår.

## Runde 5 — Asynkronisering, men ikke påtvunget aktivitet

To alltid tillatte kantvise bitflipper kommuterer mod 2, selv når kantene deler en posisjon: `T_e∘T_f=T_f∘T_e`. Deres midlertidige mellomtilstander kan likevel være forskjellige. Bevarte pariteter trenger derfor ikke en felles oppdateringsklokke. Men i den betingede `01↔10`-modellen finnes også **fire konfigurasjoner hvor ingen kantoperasjon er mulig** (hver av de to delene er homogen 000 eller 111). Dette viser at de valgte lokale reglene ikke beviser universal aktivitet. Det falsifiserer ikke ontologisk D0, men forhindrer at vi gjør «alt beveger seg alltid» til DER fra grafmodellen.

## Runde 6 — Måling skifter grensen

Start med bit 1 på posisjon 0 i en seksposisjons-organisering. En bare-lesende avlesning gir et registrert resultat, men endrer ikke prøvens binære tilstand. En reset av posisjon 0 kan endre prøvens komponentparitet. Men hvis bitverdien *overføres* til en ny, representert apparatposisjon ved `10↔01`, går prøvens paritet fra 1 til 0 mens den samlede pariteten til prøve+apparat forblir 1. Det er altså ikke sant at «invarianten er bevart» eller «invarianten er ødelagt» uavhengig av hvilken organisering vi inkluderer. Et komplett faktisk apparat krever en langt rikere modell, men moteksemplet viser logikken. Lesing er ikke alltid reset; et ikke-destruktivt målegrensesnitt og tilbakevirkning må spesifiseres.

## Runde 7 — Nær-bevaring er ikke eksakt statikk

Legg til sjeldne, uavhengige énbit-flipper med sannsynlighet ε per modellert hendelse. Ved ellers paritetsbevarende samvirker blir sannsynligheten for samme paritet etter N hendelser:
`P_same(N) = [1 + (1−2ε)^N]/2`. Med ε=0.001: N=10 gir .990089522; N=100 gir .909283402; N=1000 gir .567532261. Eksakt brøkkontroll for N≤100. Disse hendelsesantallene er ikke fundamental tid; de er modellert lokal sekvensorden. Robusthet må spesifiseres ved tillatte perturbasjoner, feilstørrelse og undersøkelseshorisont.

## Runde 8 — Hvilken GTRCM-videreføring tåler prøving?

Den nye **kandidaten P14a** er: «Når et operativt samvirkerepertoar er gitt, kan vi avlede de invariantene som dette repertoaret lar eksistere, og teste om de er komplette nok til å skille nåbare videreføringssektorer. Avgrensning av en effektiv ting krever i tillegg robusthet, intern organisering og prøving av faktisk mulig kobling med omverden.» Dette er et mål for et *derivert* regime, ikke GEN av operatorer, noder, bit, tilstand, lokal orden eller fysisk individuasjon.

**NEG:** En invariant er ikke automatisk én ting; en invariant er ikke alltid en komplett individuasjon; en bevart størrelse under snevert repertoar blir ikke universell lov; en tilsynelatende absorberende tilstand i modellen beviser ikke fundamentalt fravær av relasjonering; samplingsorden er ikke fundamental tid. Dermed må vi fremdeles utlede hvorfor nettopp de lokale samvirkene og deres begrensninger kan etableres uten ferdige relata. Den pilen fra atomos står fortsatt åpen.

### Falsifikasjonsplan

1. Sammenlikn bevaringslov kandidat under to fysisk forskjellige, men observerbart kalibrerte lokale prøverepertoarer.
2. Prøv en ny kobling som bryter gammel sektorinndeling uten å anta at den skaper et nytt individ.
3. Mål om samme effektivt avgrensede responssubsystem er robust under ulike tilstander, mikroutskiftning og grenser; falsifiser påstått universell closure ved en lovlig samvirkning som bryter egenskapen.
4. Skill operativt *bevart kvantitet*, *komplett prediktiv sektor* og *reell selvopprettholdelse*.

### Kildevei og kontroll

- GTRCM, [Foundations](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md) og [Method](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/METHOD.md).
- Sigrids [topology/dwell](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/topology_dwell/README.md).
- Bannai, Koriki, Sasada, Wachi & Yamamoto, *On Interactions for Large Scale Interacting Systems*, *Journal of Statistical Physics* 193 (2026), [artikkel](https://link.springer.com/article/10.1007/s10955-025-03550-6).
- Petri-nett: [Structural invariants in biochemical systems](https://academic.oup.com/bioinformatics/article/24/2/209/227353).
- Lokal reproduserbar kode `p14_local_invariants.py`, Python 3, standardbibliotek. Uavhengig rang- og BFS-kontroll for alle små grafer, eksakte brøker ved støytest.

— Kaja Rolf