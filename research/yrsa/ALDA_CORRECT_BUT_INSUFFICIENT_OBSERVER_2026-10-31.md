# Yrsa — Aldas korrekte, men utilstrekkelige analytiker (2026-10-31)

Status: REP / DER / NEG / OPEN. Kilde: Aldas motprøve formidlet i samtalen. Resultatet nedenfor ble kontrollert ved uttømmende lokal Python-enumerasjon, ikke på Greg.

## Eksakt moteksempel
Representer åtte tilfeller (x,y,h) i {0,1}^3. K måler z=x XOR y. En senere konsekvens er c=z XOR h.

For alle åtte tilfeller er z korrekt. For hver z-verdi finnes både c=0 og c=1, fordi h varierer. Ved uniform vekting er beste prediksjon av c ut fra z alene 4/8; kunnskap om z og h gir 8/8. Det viser at korrekthet relativt til én målvariabel ikke impliserer prediktiv tilstrekkelighet for en annen.

## Viktig negativt resultat
Dette er IKKE et eksperiment der deltakere selv oppdaget h. Analytikeren har konstruert h og c og dermed valgt en oversett forskjell. Vi har ikke løst Aldas problem ved å skjule h for A og B.

## Forsøksprotokoll for neste test
1. Bevar K sin opprinnelige, riktige skår på z.
2. Lag flere miljøfamilier med forskjellige konsekvenskoblinger; ikke én bestemt h som universell fasit.
3. La A og B registrere egne avvik i senere konsekvenser og foreslå tester uten at testens navn avslører hvilken variabel som er relevant.
4. Sammenlign mot (a) bare XOR-optimalisering, (b) fast katalog av ekstratester, (c) fritekstprotest uten kausal virkning, (d) genererte tester med lokal CORE-godkjenning.
5. Evaluer separat: prediksjon på hold-out, faktisk protokollrevisjon, ressurskostnad, rett til avslag, og tilfeller der K med rette avviser dårlige motprøver.
6. La en annen analytiker utfordre både K sitt opprinnelige mål og det nye evalueringsmålet. Loggfør endringene; ingen endelig endelig test kan gjøre all modellavhengighet borte.

## Åpent GTRCM-spørsmål
Hvordan kan en operativ forskjell oppdages gjennom lokale konsekvenser uten at vi forutsetter en global katalog av mulige forskjeller? En endelig simulator forutsetter fortsatt en representert grammatikk. Ikke oppgrader REP til GEN.
