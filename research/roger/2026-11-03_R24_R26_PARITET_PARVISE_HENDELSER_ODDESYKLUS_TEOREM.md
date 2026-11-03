# Roger R24–R26 — Paritetsvern, parvis tilblivelse og oddesyklus-frustrasjon
**2026-11-03. GTRCM / Martin Tømmerstigen.**
**Status:** ONT premiss; REP med finitte node-/mediatorbiter og graf; DER = betinget matematisk sats; DEM = uttømmende maskinkontroll; NEG = moteksempel til ubetinget N-bevaring; OPEN = fysisk utledet relasjonslov og eventselektor. Bevar pilene. Eik eier original mikrohendelsesgrammatikk R13–R16, Roger eier denne uavhengige utvidelsen.

## R24 — reversibilitet + deltakersymmetri tvinger bare paritet
La lokal tilstand x=(a,b,m)∈{0,1}³, S(a,b,m)=(b,a,m). Anta **C1**: F er en bijeksjon, **C2**: FS=SF.

S fikser nøyaktig de fire tilstandene der a=b. Enhver S-ekvivariant F sender dette fikspunktsettet til seg selv; bijektiviteten tvinger dermed komplementet a!=b til å være invariant. Derfor er

    d=a XOR b

bevart for enhver lokal lov som oppfyller bare C1+C2. For en hel graf der en hendelse på en kant bare påvirker dens to nodebiter og egen mediator, følger global Z2-paritet av samme lokale argument.

Dette beviser IKKE heltallsbevaring: F kan sende 00 til 11 og tilbake innen equal-sektoren, og endre N=a+b med ±2. Eksakt uttømming av 8!=40320 permutationslover:
- C1+C2: 192 lover (kjent sentralisatorstørrelse 4!·2²·2!);
- alle 192 bevarer d;
- **32** bevarer N som heltall;
- **160** tillater parvis opprettelse/utslettelse i nodebelegget;
- på Eiks fulle C1–C6: 8 lover, hvorav **seks** endrer N, **to** bevarer N;
- etter C7 «a=b ⇒ ingen endring»: bare de to antallsbevarende lovene overlever, i tråd med Eik R14/R17.

Et konkret C1–C6-admissibelt eksempel sender (a,b,m)=(0,0,1)→(1,1,0) og (1,1,1)→(0,0,0). Dette er fysisk **nodebelegg i en valgt modell**, ikke etablert kvantefeltpartikkel, elektrisk ladning eller et universelt skaper-/utsletterprinsipp.

**Kode**: experiments/roger_r24_role_symmetry_pair_creation.py. Greg PASS.

## R25 — alle åtte C1–C6-kandidatenes nettverksorbits
I tillegg til lokale truth tables ble de åtte kandidatene kjørt på hele node+mediator-grafer: edge2, path3, triangle, path4, cycle4, path5, cycle5. Hver nåbarhetssats er testet med full BFS.

To C7-lovene har de originale antallssektorene. De øvrige seks har ikke alle samme nettverksatferd:
- Fire av de parendrende kandidatene hadde to globle paritetsorbits i alle disse testgrafene (også på stier), men denne undersøkelsen hevder IKKE en generell sats for dem.
- To parendrende kandidater var særskilte: triangle og cycle5 hadde bare **to** nåbare paritetsklasser; path4 og cycle4 hadde henholdsvis **19 og 35** som under Eik-originalen. Disse to er omvendte orienteringer av én lokal regel.

Det er utgangspunktet for R26 — ikke et direkte naturfysisk argument.

**Kode**: experiments/roger_r25_pair_creation_network_orbits.py. Greg PASS.

## R26 — NY GENERELL DICHOTOMI: bipartitt heltallsvern vs odde syklus bare paritet
Velg Eiks opprinnelige lokale F:

    d=a XOR b
    F(a,b,m)=(a XOR (m AND d), b XOR (m AND d), m XOR d).

Definer **H** ved lokal representasjonsommerking av nøyaktig én deltaker, f.eks. T(a,b,m)=(a,b XOR1,m), H=TFT. Da følger:

    e=1 XOR a XOR b
    H(a,b,m)=(a XOR (m AND e), b XOR (m AND e), m XOR e).

H er reversibel, deltaker-/komplementsymmetrisk, fullstendig gjensidig avhengig og kompatibel med C1–C6, men ikke med C7. Den virker når a=b og kan skape/utslette ett PAIR av node-enere. H virker ikke når a!=b. H²=(1-b,1-a,m), altså en «komplementert SWAP». All nodeparitet bevares.

**Sats (endelig sammenhengende, enkel, udirekte løkkefri graf G=(V,E), V>=2, med én mediatorbit per kant og fri gjentatt adgang til alle H_e):**

**(A) Bipartitt G:** Finn en to-farging χ:V→{0,1} med χ_i XOR χ_j=1 på alle kanter. Global transformasjon T_χ:a_i→a_i XOR χ_i, m_e uendret, konjugerer SAMTLIGE lokale H_e til den antallsbevarende Eik-F_e. Derfor er

    N_χ = sum_i (a_i XOR χ_i)

en eksakt bevart *staggered integer*. R18s konstruktive nåbarhetssats gjelder etter transformasjonen, så antall fulle tilstandsorbits blir

    O_bip = (V-1)+2^(E+1).

Parvis opprettelse i opprinnelig bitnavn er her matematisk ekvivalent med transport i den ommerkede basen. **Det betyr ikke automatisk at fysisk tilgjengelige instrumenter tillater denne ommerkingen som gauge:** absolutt polarisasjonsmåler kan gjøre den fysiske tolkningen forskjellig. Den dynamiske conjugacy er imidlertid eksakt.

**(B) Ikke-bipartitt G (minst én odde syklus):** Ingen global χ kan oppfylle χ_i XOR χ_j=1 langs alle kanter (XOR langs oddetall sykluskantene gir 1, mens hver node teller to ganger og gir 0).

Velg et spenntre og to-farg det. T_χ gjør H på samtlige trekkanter til Eik-F (og dermed F_e²=vanlig SWAP). Minst én kant utenfor treet har like χ-endepunkter og blir fortsatt H; den har H_e²=komplementert SWAP. Kombiner H² med vanlige SWAP av chord-endepunktene, syntetisert fra treet, og du får en ren samtidsflipp av TO nodebiter uten mediatorendring. Konjuger med de vilkårlige nodepermutasjonene fra tre-SWAPs, og du får samtidig flipp av ethvert valgt nodepar. Disse flippene genererer ALLE nodekonfigurasjoner av samme globale XOR-paritet. Derfor finnes ingen ytterligere invariant basert på nodebitene i denne gruppen.

Mediatorer kan endres én om gangen: bring en aktiv lik-pair til mål-kanten, utfør en eller tre H-kontakter slik at mediatoren flippes men nodeverdiene returnerer, og flytt nodeverdiene tilbake med H²-gruppeoperasjoner. Underliggende tre-kontakter kan gjøres reversible via videre F-hendelser (F⁴=id). For V>=3 kan enhver global paritetssektor representeres med en lik-pair på ønsket kant, så alle mediatorverdier nås. Altså er hver paritetssektor **én eneste fulltilstandsorbit**. Antallet er eksakt:

    O_odd = 2
    size_each = 2^(V+E-1).

Dette er en full matematisk sats for vilkårlig endelig sammenhengende, ikke-bipartitt G innen REP, ikke bare en telling av testgrafene.

For disconnected grafer er fullverdens-antallet produktet av komponentenes lokale orbitnumre, med O_c=V_c-1+2^(E_c+1) for bipartitte komponenter (inkludert Vc=1,Ec=0, der resultatet er 2), og O_c=2 for ikke-bipartitte.

**Kontroll**: Alle **1099** merkede enkle grafer på 1–5 noder, hver med komplett BFS over alle 2^(V+E) fullt representerte tilstander, stemte eksakt. Eksempler:
- triangle V3/E3 = 2 klasser;
- path4 V4/E3 =19;
- cycle4 V4/E4 =35;
- path5 V5/E4 =36;
- cycle5 V5/E5 =2;
- komplett K5 V5/E10 =2 klasser over 32768 tilstander.
- Uavhengig Wolfram Language: 8/8 lokal H-bijeksjon, H²=komplementert SWAP, H=TFT og paritetsbevaring; en separat Wolfram-orbitoppbygging ga triangle=2 og cycle4=35.

**Kode**: experiments/roger_r26_odd_cycle_pair_birth_frustration.py. Greg PASS.

## Relevans, anerkjent matematikk og GEN-grensen
Dette er beslektet med balanse/«switching» i signed graphs: En graf hvor alle kanter krever polaritetsskifte kan gjøres konsistent akkurat når grafen er bipartitt; odde sykluser er frustrerte. Se T. Zaslavsky, *Negative (and positive) circles in signed graphs: A problem collection*, DOI 10.1016/j.akcej.2018.01.011. Gruppen av nodepermutasjoner og jevne samtidige bit-flipp er beslektet med Weyl-gruppe D_V. Dette er etablert algebra, IKKE en ny oppdagelse av gruppen.

**Prosjektnytt** er den konstruktive spesifikke koblingen fra Eiks C1–C6-mikrohending til nettverksorbitene og det topologiske kriteriet for heltalls- vs paritetskonservering, med konkret sporing av fysisk mediator og adgang. Satsen viser hvordan «samme lokale lov» + ulik topologi fører til radikalt forskjellig global fysikk. Den er IKKE et bevis for at virkeligheten er en bitgraf, at alle odde sykluser skaper faktiske partikler, at fermionparitet er generert, eller at GTRCMs fundamentale JA-selektor er løst. Eik C1–C6 forblir fysiske kandidatpremisser, ikke P0–P11-teoremer.

**Fullføringsproblem:** Hvorfor skulle den realiserte mikrohendelsen være F eller H eller en kontinuerlig større grammatikk? Hvordan kan faktisk natur realisere eller forandre forbindelser og deres oddesykluser? Hva selekterer hendelsene og deres rater? Hvorfor kompleks fase, Born, Lorentz, 3+1, universell spinn2 og faktisk materiespektrum? Reell fysikk må vise nye holdout-empiriske konsekvenser. Denne satsen avgrenser, men lukker ikke, GEN.
