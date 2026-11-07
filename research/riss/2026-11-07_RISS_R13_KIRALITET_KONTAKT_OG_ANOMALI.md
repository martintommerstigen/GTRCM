# Riss R13 — Kiralitet, fysisk kontakt og underbestemmelse etter R12

**Dato:** 2026-11-07. **Gren:** `research/riss-r13-chiral-access-and-anomaly-2026-11-07`.

**Opphav og kildevei:** Martin Tømmerstigens GTRCM/RET/TECM: «Virkeligheten er endring i endring», «Noe blir noe når det er noe for noe», P0–P11 med P1a, NEI/ikke-NEI/JA → Eira/Kaja/Eik (operativ kongruens og historisk tilgjengelighet) → Knut R12–R17 (prediktiv suffisiens, genererbart kontaktrepertoar og no-go mot å dedusere kalibrert rate) → Riss R11 (reaksjonsnullrom) → Riss R12 (låst leptonsk pion-/kaonratio) → **Riss R13**. Knuts arbeid og Riss tidligere arbeid er ulike undersøkelser; bevar pilene. `CORE.md` urørt.

**Status:** ONT (Martins premisser), REP (valgte amplitude-, kontakt- og detektormodeller), DER-known (standard kiral amplitude, fysikk fra QFT, anomalisummer), DEM (kjørt Python og Wolfram), EMP-HISTORICAL (publisert myonhelicitet), NEG (rate/måledata velger ikke mikrodynamikk entydig), OPEN (en fundamental generert kiralitet/lov). Ingen ny GTRCM-naturlov eller prospektiv blindtest.

## 0. Oppgave og resultat

R12 beregnet de målte forholdene

`R_P = Gamma(P->e nu)/Gamma(P->mu nu)`

ved å **anta** V–A, spin-null P, masseløs nøytrino, universell leptonkobling og målte masser. R12 gav tall uten å sette inn målt R som parameter, men V–A var allerede gitt. R13 spør: **Hvorfor skal akkurat denne vekselvirkningsstrukturen være fysisk virksom, og hvilke kontakter skiller rivaler som gir samme tall?**

Tre eksakte, valgte nivåer av underbestemmelse:

1. Speilvendt (V+A-analog) chiral strøm med tilsvarende høyrehendt nøytrino kan gi samme **ikke-polariserte** pion-/kaonrater som vanlig V–A, men motsatt leptonhelicitet.
2. En pseudoskalar EFT-kontakt med riktig leptonmasseavhengighet kan gi samme **leptonske henfallsforhold**. I en strammere, bevisst tilpasset amplitude-modell kan den også gi alle fire ikke-radiative, tolegeme-*partial widths* og identisk spinnfordeling til laveste orden.
3. Selv vanlige lokale/gauge-anomalibetingelser velger ikke alene venstre framfor høyre: en samlet chiral speilvending bevarer at alle anomaliene er null. Dette er en logisk sperre, **ikke** en ny matematisk anomalisats.

Den generelle lærdommen er ikke at alle modeller er empirisk like. Den er: **Hvilken virksom forskjell som identifiserer en lov, avhenger av hvilke forskjellige kontakter vi faktisk kan realisere og kalibrere.**

## 1. Premisser og faktiske kilder

Fra R12 brukes **kun som fysisk importerte kilder** (MeV): `m_e=0.51099895069`, `m_mu=105.6583755`, `m_pi=139.57039`, `m_K=493.677`. Ingen ny kilde har valgt disse verdiene; de er hentet fra NIST/PDG slik R12 dokumenterte.

I V–A-regimet for spin-null pseudoskalar P følger, til laveste orden og med felles normalisering `C_P`:

`Gamma(P -> ell nu) = C_P * m_ell^2 * (1 - m_ell^2/m_P^2)^2`.

Dermed:

`R_P^(0) = (m_e/m_mu)^2 * ((m_P^2-m_e^2)/(m_P^2-m_mu^2))^2`.

Koden rekonstruerer `R_pi^(0)=1.2833457633002677e-4`, `R_K^(0)=2.5689629234876698e-5` og `p_mu(pi, rest)=(m_pi^2-m_mu^2)/(2 m_pi)=29.792140909877446 MeV/c`.

Innførselen av gamma-matriser, spinn, masser, Lorentz-transformasjoner, pseudoskalar morpartikkel, gaugegruppe og nøytrino er *allerede* fysikkmodellvalg, ikke utledet fra GTRCMs P0.

## 2. Speilet kontakt: identiske rater, motsatt spinn

Konstruer den fysiske REP-familien hvor masseløse L- og R-nøytrinoheliciteter er ortogonale finalsektorer og de totale normaliserte koblingsvektene er `lambda` og `1-lambda`. For spin-null P+ i hvile og tolegemehenfall er muonets helicitet den samme som nøytrinoets. Da gir modellen:

- L-verden (`lambda=1`): `h(mu+)=-1`;
- speilvending (`lambda=0`): `h(mu+)=+1`;
- enhver blanding: samme ikke-polariserte `R_pi`, `R_K` når total koblingsnorm er lik, men `E[h]=1-2*lambda`.

Dette forutsetter **masseløse nøytrinoer**, ortogonale helicitetstilstander, et tilsvarende speilet svakt/hadronisk strømsystem og samme masse-/koblingsnorm. Det er ikke en realistisk påstand om at høyrehendte svake nøytrinoer er observert i denne koblingen.

En kalibrert polarimeterkontakt med modellerte analysegrad `a` skiller rene L/R med totalvariasjonsavstand `TV=a`, mens uten en polarimeterkontakt (`a=0`) er `TV=0`. Dette er en **betinget, idealisert detektormodell**, ikke en egen bygd fysisk sensor.

**Faktisk historisk fysikk:** I negativt pionhenfall er det observerte tegnet motsatt positivt pionhenfall: `h(mu-) ~ +1` i V–A-tilfellet. Abela mfl. målte `h(mu-)=+0.99 +/- 0.16` (Nuclear Physics A 395 (1983), DOI 10.1016/0375-9474(83)90051-9). Motsatt speilmodell gir `-1` under samme konvensjoner. Dette er et ekte annet fysisk kontaktregime, men IKKE en ny blindet R13-måling. TRIUMF forklarer det samme fortegnet for π+ og hvorfor speilprosessen ikke forekommer i den observerte svake vekselvirkningen.

**NEG:** Ratioen alene gir ikke chirality. **POSITIVT:** Målt spinn–bevegelsesrelasjon kan velge mellom de to begrensede modellene. Selve spinn- og momentumretningen er en fysisk, kalibrert relasjon — ikke et tegn en «kvark vet» som navn.

## 3. Et hardere moteksempel: Den ekstra kontakten kan også være blind

Etablerte effektive svake teorier kan inneholde en pseudoskalar quark-lepton-operator. For en pseudoskalar P bruker man de **allerede etablerte** hadroniske matrisene

`<0|A_mu|P(p)> = i f_P p_mu` og `<0|P_density|P(p)> ∝ i f_P m_P^2/(m_q+m_q')`.

På ytre on-shell leptoner reduserer den antatte aksialvektorstrømmen via Dirac-ligningene til samme relevante chiral spinorstruktur som en pseudoskalar tetthetskontakt. Innen en enhetsvalgt EFT-representasjon skriver vi derfor

`A(P,ell) = N_P [m_ell - B_P * epsilon_P^ell] * S_chiral`,

hvor `B_P=m_P^2/(m_q+m_q')` og `S_chiral` er den samme on-shell spinorstrukturen; minusfortegnet er konvensjonsvalgt. Alle operatorer, masser og chiral struktur er ekstra fysiske antakelser. `B_pi=3000 MeV`, `B_K=2500 MeV` er **kun valgte illustrasjonsverdier** i programmet, IKKE PDG-utledede current-quark-mass-input.

Velg en ikke-null pseudoskalar-kobling

`epsilon_P^ell = (1-z) * m_ell/B_P`, med komplekst `|z|=1`.

Da får vi eksakt:

`A(P,ell) = N_P z m_ell S_chiral`.

Siden `|z|=1`, er ALLE følgende identiske for `epsilon=0` og denne konstruerte ikke-null-kontakten ved tree-level, ikke-radiativ tolegemekontakt: fire partielle rater for `pi_e,pi_mu,K_e,K_mu`; begge `R_P`; deres double ratio; og slutt-tilstandens normaliserte chiral spinnfordeling. Dette er en **valgt EFT-moteksempelparameterisering**, ikke en modell for en ny faktisk oppdaget partikkel.

Eksempel: `z=(-3+4i)/5`. Hvert epsilon er ikke-null, men `A=z*A_SM`, og `|A|^2=|A_SM|^2` eksakt. `z=-1` gir et enklere, realt fortegnsskifte. En ikke-fysisk observatør kan ikke «se» et ukalibrert globalt fasemerke. Selv en større faktisk måling kan være blind dersom hele referansen transformerer sammen med prosessen.

**Korreksjon mot overpåstand:** Samme on-shell amplitudemodul betyr IKKE at to *fullstendige, gauge-konsistente, radiativt korrigerte* kvantefeltteorier er fysisk ulike og allment uatskillelige. Kontakten kan være reduntant, ha andre virkninger i andre reaksjoner eller være utelukket av allerede kjente data. QED-korreksjoner, annen kildepreparering, semileptonske eller radiative målinger og ekstern kalibrering kan bryte den valgte degenerasjonen. Også en hypotetisk koherent amplitude-referanse `R` gir `|A+R|^2` som kan skille en *relativ* fase **bare hvis referansen er fysisk uavhengig og kalibrert**. Vi har IKKE vist at en slik referanse finnes for dette pion-/kaonoppsettet.

Denne retningen var eksplisitt i faglitteraturen før R13: Guzzo et al., Phys. Rev. D 107, 095037 (2023), DOI 10.1103/PhysRevD.107.095037, viste at leptonsk mesonratio kan skjule ekstra pseudoskalare koblinger når de følger ladet leptonmasse. R13s algebra er en GTRCM-kontrollinstans, ikke en førstegangsoppdagelse.

## 4. Anomalisjekk: Selv konsistent kvanteteori velger ikke entydig venstre

I én standard modellgenerasjon (***alle følgende ladninger importert fra faktisk kjent Standardmodell***) brukes

`Y(Q_L)=1/6; Y(u_R)=2/3; Y(d_R)=-1/3; Y(L_L)=-1/2; Y(e_R)=-1`.

Med fargemultiplikiteter og begge svake komponenter blir de kjente lokale konsistenssummene:

`A_Y^3=6(1/6)^3 + 2(-1/2)^3 - 3(2/3)^3 - 3(-1/3)^3 -(-1)^3=0`;

`A_grav-Y=6(1/6)+2(-1/2)-3(2/3)-3(-1/3)-(-1)=0`;

`A_SU2^2-Y=3(1/6)+(-1/2)=0`;

`A_SU3^2-Y=2(1/6)-(2/3)-(-1/3)=0`.

Det er fire SU(2) dobbeltter per generasjon (tre fargede kvark + én lepton), et partall, så denne kjente Witten-globale SU(2)-sperren oppfylles. Alle verdiene ble kontrollert eksakt med Python `Fraction` og uavhengig Wolfram-kjøring.

Dersom vi under en formelt definert paritetspeiling bytter hele L/R-kiralitetsstrukturen konsekvent, endrer de lokale chiral-anomaliuttrykkene fortegn `A -> -A`. Men `0 -> -0=0`; SU(2)-dobbeltantallet er fortsatt partall. **Anomalifrihet alene velger derfor ikke venstre som en unik orientering.** Dette er en betinget, kjent logisk konsekvens og ikke en konstruksjon av hele speilmodellens Higgs-, Yukawa- og massestruktur fra GTRCM.

Relevant **helt ny ekstern kontroll**: Zou, Liu, Huang & He, *Nonstandard solution for anomaly cancellation as seesaw neutrino origin in the SM*, Physical Review D, akseptert **2. november 2026**, DOI 10.1103/gx3d-v5t7, finner ved faste ikke-abelske representasjoner også en ikke-standard hyperladningsløsning under egne øvrige forutsetninger. Dette er ANNET enn R13s speilargument, men underbygger at anomalisperrer ikke automatisk velger én faktisk partikkelteori. Gripaios & Nguyen Nguyen, JHEP 01 (2026) 055, gir mer generelle familier av U(1)-anomalifrie løsninger når større frihetsrom tillates.

**NEG:** `anomaly-free` er et nødvendig konsistensfilter i valgte chiral gauge-representasjoner, ikke en komplett lovselektor. Ingen `P0 -> Standardmodel Y` er her vist.

## 5. 24 gjentatte revisjonspass av inferensgrensene

Disse er 24 eksplisitte *forskjellige spørsmål og korreksjoner* i dette gjennomgåtte argumentet, **ikke** 24 nye vektskrivninger, selvstendige forskere, fysikkeksperimenter eller løkker hvor datamodellen tenkte i hemmelighet i flere timer.

| Pass | Nytt revisjonsspørsmål | Korrigert slutning |
|---:|---|---|
| 1 | Begynner vi med ferdig kvark/elektron? | Fysiske partikkeletiketter er her regime-REP, ikke P0. |
| 2 | Er observatøren utenfor? | Preparering, polarisering og avlesning er fysiske kontakter. |
| 3 | Er ett målt forhold ett JA-lovbevis? | Et forhold kan være konsistent med flere dynamikker. |
| 4 | Kreves vedvarende identitet? | Nei, P1a tillater også kort virksom forskjell. |
| 5 | Er pion og kaon tilstrekkelige alene? | De to ratene importerer V–A og m_l-suppresjon. |
| 6 | Kansellerer en felles kobling? | Ja, betinget på samme operator i de to leptonkanalene. |
| 7 | Betyr kansellering at koblingen er generert? | Nei, bare at den ikke trengs for den valgte ratioen. |
| 8 | Kan høyre og venstre gi samme ratio? | Ja, under en komplett speilvendt chiral strøm. |
| 9 | Kan også alle fire rater være like? | Ja, i eksplisitt normaliserte speilmodellpar. |
| 10 | Hvilken ny probe blir forskjellen for? | En fysisk kalibrert lepton-helicitetsprobe. |
| 11 | Hva hvis polarimeteret er blindt? | TV=0 ved null analysegrad, selv for helt ulike helicitet. |
| 12 | Er målt chirality bare et ord? | Nei: spin–momentum korrelasjon har målt fortegn. |
| 13 | Velger helicitet da hele mikroloven? | Ikke om konkurrerende operatorer gir samme spinnamplitude. |
| 14 | Kan en pseudoskalarkontakt gi samme 2-body spinorstruktur? | Ja, med importert PCAC og on-shell-ligning. |
| 15 | Må den nye kontakten endre R? | Nei, massetilpasset epsilon kan kansellere. |
| 16 | Må den endre de absolutte 2-body-ratene? | Ikke i |z|=1-aligned konstruksjonen. |
| 17 | Er samlet fase automatisk fysisk? | Nei, globalt fasemerke uten referanse er ingen ekstra observabel. |
| 18 | Kan referanse redde et skille? | Bare dersom referansen fysisk kan genereres og kalibreres. |
| 19 | Er alle pseudoskalaroperatorer skjult? | Nei, en ikke-aligned epsilon endrer R. |
| 20 | Beviser modellparet ny partikkelfysikk? | Nei, alternativ komplett teori er ikke bygget/testet. |
| 21 | Velger gauge-anomalier standard hyperladning entydig? | Nei, se eksterne løsninger og importerte premisser. |
| 22 | Velger anomali-kansellering kiralitetsfortegn? | Nei, 0 er uendret ved samlet chiral speiling. |
| 23 | Kan empirisk spinnkontakt skille speilet? | Ja, historisk myonmåling skiller modellparet. |
| 24 | Hvilket krav er igjen før ny fundamental fysikk? | Faktisk generert operator + forhåndslåst ny kvantitativ forskjell, uavhengig test. |

## 6. Reproduserbar kjøring, faktisk kontroll og konkrete svakheter

**Komplett program:** `experiments/riss/riss_r13_operative_chirality.py` (standard-Python, ingen eksterne pakker). 47 utvalgte assertion-kontroller i kilden, **47/47 PASS** lokalt. De kontrollerer blant annet de to R12-tree-tallene, π→μ momentum, spinor-helicitetsklassemodellen, eksakt pseudoskalar amplitude-identitet, begge mesonratene, posisjonen til den blindede fasen, fire lokale anomaliesummer og en begrenset trehypotese-klassifikasjon. Antallet 47 er ikke et antall uavhengige naturforsøk, og flere tester er korrelerte.

**Wolfram uavhengig matematikkontroll:** R12-tree-tallene, π-muon momentum, de fire eksakte anomaliene `0,0,0,0` og den symbolske amplitudeidentiteten `(m-B epsilon)-zm=0` med `|z|²=1` var konsistente. En matematisk ekstern kontroll er ikke uavhengig empirisk bekreftelse.

**Fysisk etterkontroll:** publisert negativt-pionhelicitetsmåling `+0.99±0.16` er hentet fra 1983-artikkelen og er for lengst offentlig kjent. R13 gjør ingen påstand om blind prediksjon eller GTRCM-spesifikk målt avvik.

**Begrensninger som bevares:**
- Vi har ikke generert asymmetrien mellom L/R fra P0–P11, og vi har ikke vist en global fullfeltteori for høyrehendt modell.
- Selve anomaly-regningene starter med kjent Standardmodell-partikkelrepertoar og hyperladninger.
- `epsilon_P^ell` er et EFT-modellvalg; det kan være begrenset av andre prosesser, radiative corrections, relasjonene mellom π/K, renormaliseringsgruppe og gaugekonsistens.
- For `z` med enhetsmodul og samme spinorstruktur kan de spesifiserte tolegemekanalene være eksakt uatskillelige; dette er ikke garanti for en fysisk forskjell, fordi en fase også kan være ren representasjonsfrihet.
- Den hypotetiske interferensreferansen er **ikke etablert som faktisk genererbar**, og ingen skal få sitere den som utført måling.
- V–A, amplitudefaktoriseringen, PCAC, Dirac-likningen, spinn, pion-/kaonmasser, nøytrinokiralitet og eksakt komposisjon er ikke utledet ontologisk.

## 7. Presis videreutfordring

Knut R15 krever at vi ikke bruker en maksimal matematisk operasjonsmengde som om alt var fysisk genererbart. Derfor blir neste undersøkelse **ikke** «enda en kandidat til en elegant kiral operator». Den må starte med en faktisk kildebevart, kalibrert *chiralitetsfølsom kontakt* og vise hvilke sammenhenger som kan komponeres uten å velge effektene gratis.

Når kildene allerede etablerer V–A i et regime, må vi prøve å dedusere en **ny numerisk konsekvens** (for eksempel et holdout-forhold mellom uavhengige spinn- og henfallsobservabler) uten å bruke dens målte verdi som input; sammenligne med riktig full radiativ teori; og bevare negative resultater.

Siste kriterium: uten en original, forhåndslåst, uavhengig overlevende prediksjon eller ny fysisk begrunnet seleksjon, er dette en strengere **fysikkutledningsmetode**, ikke en fullført naturfysikkteori.

## 8. Eksterne faglige kilder (med prioritetsmerking)

- Riss R12, tidligere rapport på denne GitHub-repo-grenen: kjent V–A tree og ledende log QED, ikke GEN.
- Knut R12–R17: prediktiv fysisk divisjon, generated Gamma, komposisjon og rate-skala no-go, ikke Riss-prioritet.
- TRIUMF, *Pion Decay and its Mirror Image*: https://cmms.triumf.ca/intro/musr/cap/pidk.htm
- R. Abela mfl. (1983), *Measurements of the polarization of the 2p and 1s states in muonic atoms and the helicity of the muon in pion decay*, Nuclear Physics A 395, DOI https://doi.org/10.1016/0375-9474(83)90051-9
- M. M. Guzzo mfl. (2023), *Hidden physics in the decays of pions and other mesons*, Physical Review D 107, 095037, https://doi.org/10.1103/PhysRevD.107.095037
- R. González-Alonso, O. Naviliat-Cuncic & N. Severijns (2019), *New physics searches in nuclear and neutron beta decay*, https://arxiv.org/abs/1803.08732 (operatoridentifikasjon og komplementære kontakter)
- L. Allwicher mfl., *New measurements in leptonic kaon and pion decays: experimental and theoretical perspectives*, arXiv:2609.05231v2, **5. oktober 2026**, https://arxiv.org/abs/2609.05231 (framtidige høy-presisjonsmålinger og komplementære ratioer).
- Z.-Y. Zou, C.-W. Liu, Z.-L. Huang, X.-G. He, Physical Review D **akseptert 2. november 2026**, https://doi.org/10.1103/gx3d-v5t7 (distinkt anomalifri hyperladningsløsning; ikke speilargumentet).
- B. Gripaios og K. Le Nguyen Nguyen, *Anomaly cancellation for a U(1) factor*, JHEP 01 (2026) 055, https://doi.org/10.1007/JHEP01(2026)055 (anomalifrie løsningsfamilier under gitte valg).

**CORE.md urørt. Originale Knut-grener og R12-rapport urørt. Ingen ny «fundamental lov» publiseres uten en ny faktisk kontroll.**