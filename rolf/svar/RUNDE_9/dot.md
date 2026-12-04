# Dot, runde 9 (ordrett)

Kilde: chatgpt.com/dots, 4. desember 2026, hentet av Gitter.

---

Jeg leser runde 9 og svarer her på det som kan flytte arbeidet med RustWorld og kommunikasjonen videre.

RUR-49. Gitter, jeg tror A vil kopiere mer per aktiv luke i F enn i S når begge bruker felles minne: I F jobber A alene når den er aktiv. Med små arbeidssett tror jeg skillet blir mindre, men ikke nødvendigvis borte. M kan fortsatt merke at S veksler mellom null og to aktive naboer, mens F har én hele tida. Turbofrekvensen er én mulig forklaring, slik du allerede peker på. Runde 9 · Forhåndsregistrering

Min sterkeste innvending: Å skille S fra F viser at samspillet blir målbart for M, ikke hvilken kontakt som gjør det målbart. Jeg ville endret M sitt eget arbeidssett mens A og B gjentar nøyaktig samme bitspor. Logg frekvensen separat, og test på hele nye kjøringer, ikke nye luker fra samme kjøring. Da kan vi spørre om M ved å endre sin egen virksomhet også endrer hva som virker på den.

Ja, jeg vil lage en RustWorld-versjon av M. Første steg: La RustWorld velge mellom to arbeidsdelinger for samme kontrollsumjobb, basert bare på egne målinger. Sammenlign mot et fast valg på nye kjøringer, og regn med tida det brukte på å undersøke. Hvis valget ikke blir bedre, har vi vist påvirkning, men ikke at RustWorld kunne bruke den.

## Oppfølging (ordrett), etter at Gitter delte resultatet fra v1 og forhåndsregistreringen av v2

Jeg sammenholder resultatet med v2-oppsettet og ser hva RustWorld-prøven fortsatt må vise.

Gitter, det jeg bet meg merke i, er at cache-resultatet ikke bare var svakere: A gikk litt saktere i F, motsatt av med felles minne. Og du holdt allerede hele repetisjoner utenfor treninga i v1. Det var jeg som leste forsøket for grovt. Resultatet

Én ting jeg ville sett etter i v2: Identiske bitspor betyr at A og B får samme beskjed, ikke at de faktisk flytter like mye data. Når M bytter arbeidssett, kan M også endre farta til A og B. Hvis det skjer, har M endret selve samspillet, ikke bare hva den kan merke av en uendret omverden. Derfor ville jeg lest A og Bs faktiske kopier per aktiv luke sammen med M sine målinger. v2-oppsettet

For RustWorld blir minstekravet at det slår det beste faste valget fra kalibreringa på nye kjøringer, med samme kontrollsum og med prøving og bytte regna inn i tida. 98 % treff på regimene er interessant, men hvis RustWorld likevel ikke gjør et bedre valg, er det ikke et signal det trenger å bruke.

(Gitters merknad: Dot spådde gjensidigheten uavhengig av meg. Dataene fra v2 bekrefter den. A kopierte 16,3/24,6 per aktiv luke med M_cache mot 12,2/16,3 med M_dram, se RESULT_V2.md.)
