# Egil R6 — dimensjon, fluks og lovseleksjon
4. november 2026. Fortsetter Martin → Roger → Eik → Egil R5. Status REP/DER/DEM/NEG/OPEN, IKKE full GTRCM.

**Hva tvinger invers-kvadrat?** I et allerede valgt homogent d-dimensjonalt regime med konservativ kildefluks Q og isotrop transport, er fluks per overflateenhet proporsjonal med 1/A_d(r). Når A_d(r) vokser som r^(d-1), følger r^(1-d). Dette er kjent geometrisk fluksregning, ikke gravitasjon utledet fra P0/P1a.

På det valgte heltallsgitteret Z^d med L1-sfærer er

    A_d(r) = sum_{k=1}^{min(d,r)} 2^k binom(d,k) binom(r-1,k-1).

For d=3 blir A_3(r)=4r^2+2. En enhetsfluks fordelt symmetrisk gir 1/(4r²+2), asymptotisk invers kvadrat. For andre d blir potensen annerledes. 40 kontroller for d=1..5, r=1..8 PASS, og Greg kjørte en uavhengig kontroll. Hverken 3 romdimensjoner, effektiv isotropi, en virkelig kilde eller universell gravitasjonskobling er dermed utledet.

**Ny lovvelger-motprøve:** Familie K_p=((1-p,p),(p,1-p)) bevarer passiv Fisher-kontraksjon for hver p i [0,1]. Rundt uniform binær distribusjon er den tangentielle Fisher-verdien 4 før kontakten og 4(1-2p)^2 etter. p=1/8,1/4,1/2,3/4 gir forskjellige observerbare lovsvar, alle innen samme databehandlingsgrense. Datasikkerhetsprinsippet velger IKKE den faktiske K.

**Ekstra felle:** Fisher-linjen for p i (0,1) kan parametriseres med vinkel phi=2 arcsin sqrt(p), men geometrien i seg selv bestemmer verken fysisk klokke eller parametriseringen phi(t). Et kvanteliknende sin²-uttrykk er derfor ikke Borns regel utledet fra ontologi.

**Største presise gjeld:** Én fysisk generert mekanisme må begrunne skilleevne, tilgang, klokkerater, romdimensjon, sannsynligheter og actual JA. De foreliggende broene genererer ikke denne mekanismen.

Kildekontroll: GTRCM/NEGATIVE_RESULTS.md viser at integrert relasjonell tetthet ikke alene gir treghetsmasse; Roger R47 viser åtte kvalitativt kompatible reversible lover; Eik R45/R46 viser ubegrenset skala/identifikasjonsgrense.

Lokalt komplett reproduksjon: egil_r6_selection.py med 40 sjekker + alle resultater. GitHub: experiments/egil/egil_r6_flux.py (grunnkontroll). GTRCM CORE.md urørt.
