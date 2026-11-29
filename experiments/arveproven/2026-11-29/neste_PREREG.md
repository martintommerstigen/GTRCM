# Neste forsøk, foreslått av armene selv (forhåndsregistrert av Gitter 29.11.2026 før kjøring)
Kilde: I fase 2 foreslo fire av fem nye samtaler, uavhengig av hverandre, en kontroll som krediterer en tilfeldig handling fra agentens egen nylige historikk eller samme regime (B: samme miljøfase; C: siste ti handlinger; E: regime_shuffled). D (og A i fase 1) foreslo en kontroll med samme andel riktig kreditering som latest_action, men uten tidskobling.
Kode: Riss R28 urørt, utvidet i neste_forsok.py med egne tilfeldighetsstrømmer for kreditering. 240 frø, forsinkelse 3 og 10.
Varianter: matched, latest_action, recent10 (tilfeldig blant siste 10 egne handlinger, inkludert nåværende), regime (tilfeldig blant egne handlinger siden siste regimeskifte), agree_p (riktig handling med sannsynlighet p, ellers den andre; p = latest_action sin målte treffrate ved samme forsinkelse), none_random_tie.
Målt: totalt riktige, før/etter skiftet, og treffrate (andel krediteringer der kreditert handling = handlingen som ga konsekvensen).
Gitters spådommer før kjøring:
S1 latest_action treffrate: ~0,75 ved forsinkelse 3, litt lavere ved 10.
S2 agree_p ligger innen 3 riktige av latest_action ved forsinkelse 3 (p 0,6). Bom betyr at strukturen i feilene, ikke bare andelen, betyr noe.
S3 recent10 ligger innen 5 av latest_action ved forsinkelse 3 (p 0,6).
S4 regime ≈ recent10 (innen 3).
S5 Etter skiftet taper latest_action mer enn matched relativt sett (tregere omstilling), fordi 1-ere fra sjeldne riktige utforskninger krediteres den gamle grådige handlingen.
