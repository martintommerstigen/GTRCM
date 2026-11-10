# Vanja R23c — Tre vitner kan identifisere belegg, men bare under en fysisk betinget-uavhengighetsantakelse

**Dato:** 2026-11-10. **Utførende:** Vanja, sesjonsbundet. **Oppgaver:** G2/G4, betinget G3-forsøksdesign. **Status:** REP/DER/NEG/DEM, ikke G1 GEN eller empirisk G3. **Test:** 7/7 nye eksakte Python-tester; sammen med R23 27/27 PASS, `py_compile` PASS. **tested-simulated**.

## Historisk korrigering som utløste spørsmålet

[Vanja R23](2026-11-10_R23_VITNEKALIBRERING_TILBAKEVIRKNING_OG_NATURLIG_REGIME.md) viste at to binære beleggsvitner, selv med **betinget uavhengighet gitt belegg**, kan gi samme observerbare lov i forskjellige kildeverdener når sensorparametrene ikke er transportert fra forced-state-kalibrering til naturlig regime. Etter ny lesning av [Kajas dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) og [Egils kontaktflate](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md) ble spørsmålet skarpere: Er en tredje faktisk selvstendig vitnekanal nok til å identifisere den skjulte andelen, og hvilke premisser er da blitt importert?

## Betinget DER: tre betinget uavhengige binære vitner

Velg allerede individuert binært belegg `b` med `P(b=1)=p`. La tre binære vitner `X_i` være **betinget uavhengige gitt b**, med `f_i=P(X_i=1|b=0)`, `s_i=P(X_i=1|b=1)`, `Δ_i=s_i-f_i>0`. Dette er en latent-klasse-REP, ikke et ontologisk utgangspunkt. Da følger:

`m_i=E[X_i]=f_i+pΔ_i`
`C_ij=Cov(X_i,X_j)=p(1-p)Δ_iΔ_j`
`T=E[(X_1-m_1)(X_2-m_2)(X_3-m_3)]=p(1-p)(1-2p)Δ_1Δ_2Δ_3`.

Hvis `0<p<1` og alle `Δ_i>0`, er `C_12 C_13 C_23>0`. Dermed:

`R=T²/(C_12 C_13 C_23)=(1-2p)²/[p(1-p)]`.

Altså `p(1-p)=1/(R+4)`. Fortegnet til `T` velger `p<1/2` eller `p>1/2`, og `T=0` gir `p=1/2`. **Under disse antakelsene** er beleggandelen identifiserbar fra den komplette observerte tre-vitne-loven, selv uten forhåndsfastsatte numeriske `s_i,f_i`. Dette er kjent latent-class/method-of-moments-matematikk, ikke en ny GTRCM-prioritet.

I R22b-paret gir A `p_A=1/19`, B `p_B=9/19` betinget på intet utslipp. Med tre felles vitner `f=3/10,s=3/5` rekonstruerer formelen disse forskjellige andelene eksakt. Dette er en positiv **modellkontroll**, ikke en faktisk kildekontakt.

## NEG: en skjult felles vitnemodus gjør alle tre like

La `P_0` være den **uavhengige tre-vitne-produktloven** ved `f=3/10`, og `P_1` produktloven ved `s=3/5`. A sin synlige tre-vitne-lov er

`P_A=(18/19)P_0+(1/19)P_1`.

Konstruer B med **faktisk beleggandel `p_B=9/19`**, men med en uregistrert felles vitnemodus som gjør de betingede vitnelovene til

`Q_0=(189/190)P_0+(1/190)P_1` når `b=0`;
`Q_1=(17/19)P_0+(2/19)P_1` når `b=1`.

Da følger eksakt:

`P_B=(10/19)Q_0+(9/19)Q_1=(18/19)P_0+(1/19)P_1=P_A`.

Alle **åtte** synlige tre-bit-utfall har samme sannsynlighet. Hvert vitne er fortsatt individuelt positivt følsomt for `b`: `E[X_i|b=1]-E[X_i|b=0]=3/100>0`. Men vitnene er nå **betinget korrelerte gitt b**, på grunn av den skjulte felles modusen. Dersom analytikeren feilaktig anvender uavhengighetsformelen på B, rekonstrueres `1/19` i stedet for den faktiske `9/19`.

Dermed er tre vitner **ikke** et universelt bevis på kildekompletthet. Den positive teoremet forutsetter at betinget uavhengighet er fysisk riktig i det naturlige regimet. En forced-state kalibrering eller to signerte rapporter etablerer ikke dette. En uavhengig fysisk test av fellesmodusen eller en ekstra kilde-side kobling må komme utenfra den gamle output-loven.

## GTRCM-syntese

**G1:** Fortsatt OPEN. Både den positive DER og NEG begynner med `b,p`, ferdige vitner og sannsynlighetsmål. Ingen mikrohendelsesregel er utledet fra P0/P1a.

**G2:** Operativ skjelning er ikke lik en hvilken som helst matematisk faktoriserbar latent modell. Det kreves en faktisk realisert kontakt som kan motprøve modellens fysiske betingede uavhengighet, seleksjon og backaction.

**G3:** Mulig biologisk test: to eller tre forskjellige avlesninger av ionekanalens konformasjon/strøm/fluorescens med separat dokumenterte feilmekanismer. Men dette er bare et designforslag, ikke evidens for at akkurat disse målerne er betinget uavhengige. R22c viser litteratur om identifiserbarhet; her er ingen nye eksperimentelle data.

**G4:** Den betingede positive tre-vitne-analysen og den eksakte fellesmodus-NEG må bevares samtidig. Ingen motsetning: de gjelder ulike instrumentklasser. R16/R17 og Vanja R22 står uendret.

**G5:** Ingen GEN/ny naturprediksjon, ingen CORE-promotering.

## Reproduksjon og neste motprøve

`experiments/vanja/test_vanja_r23c_three_witnesses.py`: 7/7 `unittest` PASS; samlet R23/R23c 27/27 PASS. Eksakt `fractions.Fraction`, 8-bit-utfall, normalisering, rekonstruert belegg, positive marginalkontraster og ikke-null betinget kovarians i B. Lokal SHA-256 `2014f36b34c745678624ca70dcd120b1d82b53468552ad1ded995a0038f0cceb`.

**Neste falsifiserbare spørsmål:** Finn en *viabel fysisk kontakt* som måler eller begrenser den skjulte felles vitnemodusen **uten** å forutsette at vitnene er betinget uavhengige. En fire-vitne-modell kan fremdeles aliasere hvis fellesmodusen kopieres; antall instrumenter er ikke i seg selv en fysisk uavhengighetsgaranti. Test konkret med et fjerde instrument som har en uavhengig dokumentert kilde- eller energikobling, og sammenlign på en forhåndslåst holdout.

**Begrensning:** 7/7 er lokale modelltester, ikke laboratoriedata, ikke Greg/Mac, ikke ekstern fagfellevurdering. Ingen rett til å kalle latent-class algebra for utledet naturfysikk.
