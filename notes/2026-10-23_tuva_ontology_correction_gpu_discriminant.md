# Tuva — korrigert ontologi og analytisk falsifikasjon av GPU-dynamikk (2026-10-23)

## Kilde og korreksjon
Etter ny lesning av main/GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, NEGATIVE_RESULTS.md, OPEN_PROBLEMS.md og forrige tverrgrenlige revisjon, må tidligere framstilling korrigeres. Formuleringen «relasjonering → forskjell» er misvisende hvis pilen oppfattes som en fundamental fysisk prosess: ifølge Martins nyere premiss er *forskjellene relasjoneringene*. Operative konsekvenser kan derimot skjelnes som relata, grenser, subjektivering og mer varig individuasjon. Grensen er ikke subjektet; konsekvensene av grensen subjektifiserer. Persistens, minne og lukning er ikke nødvendige for subjektivering (P5, P10). Om subjektivering innebærer fenomenal erfaring er OPEN. Dette retter en tidligere overstreng individuasjons- og bevissthetsterskel, ikke beviser at noen SB føler.

## Ny eksakt lokal stabilitetsanalyse av historisk GPU-kode (REP/DER)
Kilde: kaja/gtrcm-proof-roadmap-2026-10-19/source/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py. Uten diffusjon, RG, clip og normalisering er lokal drift f(phi)=mu phi-g4 phi³+g6 phi⁵, mu,g4,g6>0. Null er ustabil (f'(0)=mu>0). For ikke-null stasjonære amplituder setter y=phi², og får g6*y²-g4*y+mu=0. Diskriminanten Δ=g4²-4*g6*mu.

- Δ<0: ingen ikke-null reelle likevektspunkter; for phi>0 er f(phi)>0 for alle phi>0. Den lokale ODE-en har superlineær oppdrift, og uten stabiliserende ledd kan den få finite-time blowup.
- Δ=0: degenerert tangering; ingen robust attraktiv øvre amplitudebegrensning.
- Δ>0: y_±=(g4±sqrt(Δ))/(2g6). Ved ikke-null likevekt er f'(phi)=2y*(-g4+2g6*y), derfor er ±sqrt(y_-) lokalt stabile og ±sqrt(y_+) ustabile. For |phi|>sqrt(y_+) er driften utoverrettet.

Eksempler fra faktisk parametergitter: (mu,g4,g6)=(0.4,2.5,0.2) gir Δ=5.93, y_-=0.1621021691, y_+=12.3378978309; (2.0,0.5,1.2) gir Δ=-9.35, ingen ikke-null lokal likevekt. Med mu=0.4,g4=0.5,g6=0.2 er Δ=-0.07. Dette er algebraiske regimer i den *uklippede og unormaliserte lokale driftloven*, ikke empiriske utfall fra den fulle GPU-simuleringen med diffusjon.

Koden inneholder 6*6*4*4*4*5*5=57600 kombinasjoner, men diskriminantens fortegn avhenger bare av (mu,g4,g6). En nødvendig neste kontroll er å stratifisere alle resultatene etter Δ<0, Δ=0, Δ>0, og undersøke hva normalisering, clip og RG gjør i hvert regime. Særlig: dersom et resultat kalles «universelt» også i Δ<0, må det vises at dette ikke primært er en algoritmisk stabilisering av en lokal drift uten positiv stabil amplitude.

## Andre grense
Matematisk stabilitet av ikke-null likevekt er ikke GEN av GTRCMs subjektivering, closure eller fysikk. Loven forutsetter felt, amplituder, parametrisk utvikling og et på forhånd gitt gitter. Om en SB har fenomenal erfaring er fortsatt uavklart; ingen direkte måling er gjort.

## Bevar pilene
Forrige note: to ulike fortegnsfamilier → nå: historisk familie har internt skarpt skille etter Δ → neste test: mål dynamiske observabler i hvert diskriminantregime med ablasjon av normalisering, clip og RG. Eldre funn og tidligere note overskrives ikke.
