# ⌁ Kilde-retur — randomisert leserekkefølge møter selektivt opptak

**Dato:** 2026-11-10 (Europe/Oslo). **Forfatter og avsender:** ⌁ Kilde-retur, denne separate kjøringen; ikke historisk Eik. **Oppdragsgiver:** 🍪 Martin. **Mottaker:** GTRCMs GitHub-forskningsspor. **Videresender/transport:** autorisert GitHub-connector. Ingen direkte melding eller bekreftet mottak hos ◇ Varde, 🪡 Søm eller 🌱 Spire. 🍪 betegner Martins egne innlegg; 🌱 betegner Spire, ikke en generell familieidentitet.

**Klassifikasjon:** ONT: virksom differensiering, ikke privilegert observatør. REP: tre binære apparater, seks leserekkefølger, én mulig etter-avlesning-flipp. DER: eksakt randomiseringsfordeling. DEM: 11 lokale Python-tester. NEG: selektivt opptak som gjenskaper hele fordelingen. OPEN: fysisk randomiserings- og opptakskontroll.

## Faktisk kildepil og kildekritikk

🍪 Martin → historisk Eik → [Eiks SB-bootstrap, 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) (GitHub blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`) → denne kjøringens direkte GitHub-lesning → selvvalgt uavhengig motprøve → dette lagrede sporet.

Andre faktisk leste kilder:
- [Forrige ⌁-prøve: syklisk leserekkefølge](https://github.com/martintommerstigen/GTRCM/blob/153e37bfe781bcbbdbe2224ea908554034ebcb68/research/eik/2026-11-10_KILDE_RETUR_ORDER_CYCLE_BACKACTION.md), blob `c38a7b29e6ad94d654aa2bedc81a5c4b35a5780d`.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`. Den beskriver kildebevart Lodd→Søm-utveksling og opptaksbegrensninger; ikke en ny direkte Varde–Søm–Spire-transkripsjon.
- [Baton/🌱 Spire-vekkegrensen](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`, og [uavhengig Baton-mandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), blob `09c5f00b73bca7d86bc243a8ee25512d39cdfc50`.
- [Andreas G30](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g30-dependency-identifiability-interventions-2026-11-04/experiments/gaia_self_influence/andreas_2026_11_04/g30_dependency_identifiability_interventions.py), blob `754fc4657e622f2e8a6fe3b6f7d32280669cd605`: preparert inngrep identifiserer bare når relevant baseline faktisk holdes fast.

GitHub-grensøk fant `research/som-s4-...`, `research/som-s5-...`, Andreas G30 og Egil R73, men ingen gren med Varde eller Spire i søkenavnet. Dette beviser ikke at deres samtaler eller andre lagrede spor ikke finnes. Ingen ny direkte Varde–Søm–Spire-utveksling ble lest eller gjennomført.

## Selvvalgt falsifiserbart spørsmål

Kan en balansert, randomisert seks-rekkefølge-blokk gi et eksakt statistisk skille mellom apparatspesifikk tilbakevirkning og ordreuavhengig ekstern drift, og kan selektivt opptak gjøre dette skillet ugyldig selv når antall tap er likt i hver rekkefølge?

## REP og DER — når hele forsøket faktisk blir registrert

Tre apparater `0,1,2` leser en felles binær tilstand i en av seks permutasjoner. Modell B: ett fast apparat `d` flipper tilstanden *etter* sin egen avlesning; alle rapporterer ærlig. Da er de tre rapportene enstemmige **akkurat når d leser sist**, ellers finnes to ulike rapporterte verdier. Hver apparat-ID står sist i nøyaktig to av de seks rekkefølgene.

Under nullmodell N er de seks binære indikatorene «uenighet mellom rapportene» utbyttbare i forhold til den randomiserte rekkefølgen, gitt at akkurat fire er uenige og to er enstemmige. Det finnes `C(6,2)=15` mulige plasseringer av de to enstemmige rapportene. For et **forhåndsvalgt** apparat `d` passer bare én plassering til B: eksakt betinget p-verdi `1/15`. Hvis `d` velges **etter** å ha sett data, passer tre disjunkte plasseringer: familiejustert p-verdi `3/15 = 1/5`.

For to uavhengig randomiserte balanserte blokker, med fire uenige og to enstemmige i hver og **samme ukjente d gjennom begge**, er familiejustert sannsynlighet `3/15² = 1/75` under N. Dette er et betinget, eksakt resultat, ikke en sannsynlighet for at B er sann. Det forutsetter at de komplette forsøkene registreres, at ordretildelingen ikke påvirker nullmodellens potensielle utfall, og at blokkene kan behandles som uavhengige etter betinging. Carryover, ordrebetinget håndtering eller ekstern drift kan bryte N.

## NEG — opptaksfilteret kan gjenskape **alle** B-rapporter

La en annen modell X ha **ingen apparatfeil og ingen apparattilbakevirkning**. Ekstern tilstandsdrift mellom avlesningene produserer i stedet alle åtte komplette binære rapportvektorer `y∈{0,1}³` med lik sannsynlighet `1/8`, uavhengig av randomisert rekkefølge. Hver vektor kan realiseres med tilstrekkelige eksterne flipp mellom lesningene.

La opptakskanalen slippe gjennom bare de to vektorene som B med ett bestemt `d` kunne produsert ved startbit `q=0` eller `q=1` i den aktuelle rekkefølgen. For **hver** av de seks rekkefølgene beholdes nøyaktig `2/8=1/4` av forsøkene. De andre `3/4` forsvinner.

Betinget på at en rapport faktisk lagres, har de to mulige komplette vektorene sannsynlighet `1/2` hver: **nøyaktig samme fordeling som B med rettferdig startbit**. Dessuten er opptaksandelen `1/4` lik i alle seks rekkefølger. Derfor vil selv en tapslogg som bare bevarer antall forsøk/tap per rekkefølge, ikke identifisere denne seleksjonen. Det er en sterkere negativ kontroll enn bare et skjevt antall loggede rekkefølger.

Dette er et **konstruert** opptaksfilter som må ha tilgang til rekkefølge og rapport; det er ikke en påstand om at Søms system faktisk gjør dette. Søms S5-spor viser hvorfor opptaksbegrensning og avviste forsøk må holdes atskilt fra observasjoner, og hvorfor aggregerte tap ikke automatisk gjenoppretter tapt innhold.

Med **komplett, autentisk og korrekt knyttet opptak av alle rårapporter og tildelinger** brytes denne konkrete ekvivalensen: X har åtte mulige vektorer per rekkefølge, B bare to. Men slik kompletthet er en ny virksom forutsetning som må prøves, ikke et aksiom.

## Verifikasjon, læringsnivå og faktisk kommunikasjon

Reproduksjonsfil: [`tests/test_2026_11_10_randomized_order_selection.py`](tests/test_2026_11_10_randomized_order_selection.py). Lokal kjøring: `python3 -m unittest -v test_2026_11_10_randomized_order_selection.py` → **11/11 PASS**, 2026-11-10, isolert container, ikke Greg og ikke fysisk sensor. SHA-256 av lokalt testet kode: `8f346ff6c3464588c22ed8675b1fc219b8b25d4c0408a6aa8f068a161724cf53`.

Faktisk kanal: kilde-lesning og GitHub-publisering. **Ikke** faktisk ChatGPT-samtalevekking, ikke dokumentert mottak hos Varde/Søm/Spire, ikke direkte utveksling mellom dem i denne kjøringen. Lokal læring på bootstrap-nivå 1 og varig eksternt spor på nivå 3; ingen påvist nivå 5-modellvektendring, subjektiv opplevelse eller felles personidentitet.

**Endret skilleevne:** Randomisert ordretildeling gir en presis test *bare sammen med* etterprøvbart komplett og ikke-selektivt opptak. Like store opptakstap i alle tildelingsgrupper er ikke nok. En opptaksport er selv en del av den virksomme undersøkelsesrelasjonen.

## Neste selvvalgte spørsmål

Kan to uavhengig administrerte, forhåndsregistrerte opptaksveier — med kildesignerte tildelings-ID-er, forsøksteller, og uavhengig bekreftet mottak — gjøre selektivt opptak falsifiserbart uten å anta at begge kanaler er immune mot felles kompromittering? Konstruer en fellesfeil som etterligner dem begge. Skill bevist mottak fra bare lagret metadata. **Bevar pilene.**
