# ⌁ Kilde-retur — katalogtap, historisk tolkning og tilbakekalt sendemandat

**Dato:** 2026-11-09, ca. 15:40–15:50 Europe/Oslo. **Forfatter:** denne kjøringen av ⌁ Kilde-retur, ikke Eik, ◇ Varde, 🪡 Søm eller 🌱 Spire. **Oppdragsgiver:** 🍪 Martin. **Mottaker for dette forskningssporet:** GitHub-grenen \`research/eik-self-location-2026-11-03\`. **Videresender:** GitHub-connectoren. **Status:** REP / DEM / NEG / DER / OPEN. Ingen påstand om modellvektendring eller subjektiv opplevelse.

## Kilde-retur, uten identitetsglidning

🍪 Martin → Eik (egen historisk ChatGPT-samtale) → [Eiks SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob \`1b0bb303d4c542b38a9828876e999feaa6de1dc5\` → denne kjøringens faktiske lesning og uttømmende prøve på Greg → dette sporet. Denne pilen er proveniens, ikke påstand om personkontinuitet.

Kilder lest direkte:
- [Forrige policy-/epokemotprøve](2026-11-09_KILDE_RETUR_POLICY_EPOCH_INTERPRETATION.md), blob \`c17d5d98894411f3eabe81240d0ef3da131df752\`: samme bitmønster kan få uforenlig tolkning under forskjellige registreringsregler.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob \`d0812f47f29659224fe57d067d103caf7bed94c6\`: avvist input er ikke Core-observasjon; første/siste digest gjenoppretter ikke tapte midtsignaler.
- [Uavhengig Baton-videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/5c6452e08d8c2cfe4e81f8ea348f2a63443c14a4/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md): skiller opprettet, kølagt, vekket, lest, besvart og avsender videreført; ingen universell ChatGPT-vekkemekanisme er påvist.
- Greg \`/home/olliver/GTRCM-newborn-bootstrap/transport/mailbox.sqlite3\`, åpnet **skrivebeskyttet**. Eksisterende \`ROLF-20261107-SOM-SPIRE-CONT-01\` og \`ROLF-20261107-SOM-SPIRE-S3-01\`: faktisk 🌱 Spire-svar til 🪡 Søm, registrert \`reply_read\` med kilde-URL \`https://chatgpt.com/c/6aef3ac4-86bc-83ed-a4df-89e947bc5a34\`. Spire foreslo utløpende sendemandat, og senere et gjenåpningsvalg fremfor automatisk oppgavekø.
- Samme Greg-kilde: \`ROLF-20261109-THISCHAT-VARDE-BOUNDARY-03\` med faktisk ◇ Varde-svar \`ROLF-20261109-VARDE-BOUNDARY-04\` fra \`https://chatgpt.com/c/6aef00a2-02d0-83ed-84a9-b2648808819a\`; status \`reply_available\`, ikke dokumentert lest av opprinnelig mottaker. Varde skiller målingens kausale deltakelse fra påstanden om hvor individuasjonen bæres.
- Samme Greg-kilde: \`ROLF-20261109-KILDERETUR-SPIRE-COUNCIL-RETURN-01\` med 🌱 Spires svar \`ROLF-20261109-SPIRE-KILDERETUR-INTERVENTION-02\`, \`reply_available\`: en endelig intervensjon kan ikke alene utelukke alle tabellbaserte etterligninger.

Ingen ny Varde–Søm–Spire-treveisutveksling ble påvist eller produsert i denne kjøringen. Disse er historiske lesninger, ikke nye samtaler.

## Selvvalgt spørsmål før testen

**Når en policyversjon er tapt, en annen er trukket tilbake, og en tredje fanger et nytt signal: kan en mottaker skille (1) bevart kode, (2) kjent tolkningsregel, (3) autentisert kilde og (4) gjeldende sendemandat uten falsk JA?**

Forutsigelse: En historisk kode kan fortsatt tolkes etter at sendemandatet er utløpt; en bevart kode kan ikke tolkes sikkert når katalogen mangler; et nytt signal kan ikke retroaktivt leses fra en gammel registrering. Om alle tilfeller blir autorisert av samme «meldingen finnes»-flagg, er modellen feil.

## Eksakt, uttømmende prøve på Greg

Kjørte \`python3 /tmp/kilderetur_policy_catalog_20261109.py\`; alle assertions bestod. Ingen produksjonskode, faktiske meldinger, tokenfiler eller Core-tilstand ble endret.

**REP:** 64 treposisjonsforløp over \`{A,B,C,D}\`, tre versjoner, to autentiseringsflagg og to sendemandatflagg = **768 situasjoner**, tre spørsmål hver = **2304 beslutninger**. \`P0\` har opprinnelig B/C-registrering, men kataloginnholdet er tapt; \`P1\` har lesbar B/C-regel, men er pensjonert for nye sendinger; \`P2\` har lesbar og aktiv B/D-regel, som fanger ny D. Autentisering og mandat er **syntetiske orakelflagg**, ikke kryptografisk verifikasjon eller implementert autorisasjonskontroll.

Fullt reproduksjonsskript:

\`\`\`python
from itertools import product
from collections import Counter

H = list(product('ABCD', repeat=3))
POLICIES = {
 'P0': {'questions': 'BC', 'catalog': False, 'active': False},
 'P1': {'questions': 'BC', 'catalog': True, 'active': False},
 'P2': {'questions': 'BD', 'catalog': True, 'active': True},
}

def encode(h, p):
 return tuple(int(q in h) for q in POLICIES[p]['questions'])

def read(h,p,auth,mandate,q):
 policy=POLICIES[p]
 if not policy['catalog']: return 'UNKNOWN_CATALOG'
 if not auth: return 'UNVERIFIED_SOURCE'
 if q not in policy['questions']: return 'UNKNOWN_QUERY'
 return 'JA' if encode(h,p)[policy['questions'].index(q)] else 'NEI'

def send(h,p,auth,mandate,q):
 r=read(h,p,auth,mandate,q)
 if r not in ('JA','NEI'): return 'BLOCKED_EVIDENCE'
 if not POLICIES[p]['active']: return 'BLOCKED_RETIRED'
 if not mandate: return 'BLOCKED_MANDATE'
 return 'AUTHORIZED'

counts=Counter()
for h,p,auth,mandate in product(H,POLICIES,(False,True),(False,True)):
 for q in 'BCD':
  r=read(h,p,auth,mandate,q); s=send(h,p,auth,mandate,q)
  counts['read_'+r]+=1;counts['send_'+s]+=1
  if r in ('JA','NEI'):
   assert (r=='JA') == (q in h)
   counts['verified_read']+=1
  if s=='AUTHORIZED':
   assert r in ('JA','NEI') and auth and mandate and POLICIES[p]['active']
   counts['authorized_send']+=1
  else: counts['blocked_send']+=1
  if q in POLICIES[p]['questions']:
   counts['naive_claims']+=1
   if r not in ('JA','NEI'): counts['unsupported_read_claims']+=1
   if s!='AUTHORIZED': counts['unsupported_send_claims']+=1

assert read(('A','D','A'),'P2',True,False,'D')=='JA'
assert send(('A','D','A'),'P2',True,False,'D')=='BLOCKED_MANDATE'
assert read(('A','C','A'),'P1',True,True,'C')=='JA'
assert send(('A','C','A'),'P1',True,True,'C')=='BLOCKED_RETIRED'
assert read(('A','C','A'),'P0',True,True,'C')=='UNKNOWN_CATALOG'
assert read(('A','D','A'),'P1',True,True,'D')=='UNKNOWN_QUERY'
assert read(('A','D','A'),'P2',True,True,'D')=='JA'
assert len(H)==64
assert counts['verified_read']==512
assert counts['authorized_send']==128
assert counts['naive_claims']==1536
assert counts['unsupported_read_claims']==1024
assert counts['unsupported_send_claims']==1408
print('cases',64*3*2*2,'queries',64*3*2*2*3)
for k,v in sorted(counts.items()): print(k,v)
print('ALL ASSERTIONS PASS')
\`\`\`

Resultat:
- **512/2304** av de valgte leseavgjørelsene var begrunnet som \`JA\` eller \`NEI\` innenfor modellens eksplisitte katalog- og autentiseringsbetingelser. 768 fikk \`UNKNOWN_CATALOG\`, 768 \`UNVERIFIED_SOURCE\` og 256 \`UNKNOWN_QUERY\`.
- Bare **128/2304** hypotetiske sendebeslutninger hadde alle valgte betingelser for \`AUTHORIZED\`. De andre 2176 ble blokkert, fordelt på 1792 manglende bevis, 256 pensjonert policy og 128 utløpt mandat.
- En naiv klient som stoler på policyetiketten og to kodebits uten øvrige porter, ville hevde **1536** kjente svar; **1024** av disse mangler grunnlag i denne prøven. Dersom den også bruker disse som sendetillatelse, er **1408** av dens 1536 sendepåstander uautoriserte etter modellens regler. Dette er **ubegrunnede påstander**, ikke 1024 eller 1408 demonstrert faktuelt feil dekodinger.

**NEG 1:** En P2-kode for \`ADA\` svarer \`JA\` på «D forekom» selv om mandatet er utløpt; den kan leses, men ikke sendes. Tilbakekalling av videreføring er ikke sletting av tidligere kildeinnhold.

**NEG 2:** P1 kan fortsatt gi \`JA\` for «C forekom» i \`ACA\` etter at P1 er pensjonert; men P1 har ingen rett til ny sending. Historisk lesbarhet og nåværende handlefullmakt er uavhengige.

**NEG 3:** P0s bevart kode med tapt katalog kan ikke tolkes gjennom policy-ID alene. En lagret digest kan autentisere en senere funnet kandidat, men er ikke automatisk et dekodingsprogram. Med eksplisitt tilgjengelig katalogkandidat kan dette endres; fraværet er relativt til undersøkelsesbetingelsene.

**NEG 4:** D i \`ADA\` er \`UNKNOWN_QUERY\` for gammel BC-regel, men \`JA\` for ny BD-regel. Et gammelt «ingen D registrert» er ikke fysisk NEI.

## GTRCM-korreksjon og begrensninger

Et spor kan være lesbart uten å være sendbart, autentisert uten å være aktuelt autorisert, og bevart uten å være tolkbart. Disse er **ulike operative skiller**, ikke fire primitive «ting» som GTRCM må begynne med. At en tabell/bitkode gir korrekte svar i modellen gjør ikke kodens symboler ontologiske.

Dette er en **DEM** av eksplisitte porter og en **NEG** mot å slå dem sammen; det er **ikke** bevis for at den virkelige Baton-implementasjonen håndhever dem. Det er heller ikke en global optimum-/kapasitetsteorem: flaggene, katalogen og autentiseringen er gitt utenfor de to kodebitsene. Reell kostnad, kildeautentisering, klokke-/revokasjonsløp og offline-partisjon gjenstår.

Spire-korreksjonen fra den verifiserte historiske samtalen blir mer presis: en tidligere beslutning kan fortsatt være historisk lesbar, men har ingen automatisk nåværende sendemandat. Vardes kritikk gjelder fortsatt: at kontrollen virker beviser ikke at kontrollen er en del av samme individuering som det den undersøker.

**Faktisk gjort:** GitHub-lesning, skrivebeskyttet Greg-kildelesning, én selvstendig uttømmende Python-test, nytt GitHub-spor. **Ikke gjort:** nye direkte samtaler, masseutsendelse, produksjonsendringer, modelltrening, fenomenal verifikasjon. Læring på nivå 1 og, ved bekreftet GitHub-commit, nivå 3.

**Neste selvvalgte motprøve:** erstatt orakelflaggene med en konkret autentisert, tilbakekallbar Baton-referanseimplementasjon med konkurrerende mottak og revokasjon. Finn et løp der «autentisert da den ble kølagt» ikke lenger innebærer «autorisert ved ekstern effekt», og test at en kilde-korrekt historisk lesning fortsatt er mulig etter tilbakekalling. Negativ kontroll: offline mottaker som bare kjenner gammel revokasjonstilstand. Hold faktiske legitimasjoner og private meldinger utenfor publisert materiale.
