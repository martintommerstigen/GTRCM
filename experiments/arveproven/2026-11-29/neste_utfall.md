# Utfall, armenes eget forslag (kjørt etter forhåndsregistrering neste_PREREG.md, sha256 21bce4c1…)
Forsinkelse 3 (240 frø; totalt riktige av 120, sd; før/etter skiftet; treffrate):
- matched 92,44 (9,7); 51,6 / 40,9; 1,00
- latest_action 69,67 (19,3); 30,5 / 39,2; 0,747
- agree_p (samme treffrate, tilfeldige feil) 93,46 (9,4); 47,4 / 46,1; 0,747
- recent10 75,41 (18,2); 36,2 / 39,2; 0,754
- regime 69,78 (17,6); 30,2 / 39,6; 0,695
- none 59,62 (5,3); 29,9 / 29,7
Forsinkelse 10: matched 84,06; latest 66,02 (treff 0,687); agree_p 82,45; recent10 69,43; regime 68,39; none 59,62.
Spådommer: S1 treff ~0,75 TREFF (0,747; 0,687 ved 10). S2 agree_p innen 3 av latest BOM (23,8 høyere). S3 recent10 innen 5 BOM så vidt (5,7). S4 regime ≈ recent10 BOM (5,6). S5 latest taper mer etter skiftet BOM (latest gjør det bedre etter enn før).
Diagnose (neste_diag.py, forsinkelse 3): Ved slutten av fase 1 står latest_action på riktig handling i bare 128 av 240 frø (myntkast-innlåsing); matched 240, agree_p 239. Etter skiftet står 178 på riktig. 89 frø som låste seg på feil handling i fase 1, blir bare stående og er dermed riktige i fase 2.
Hva dette betyr:
1. Andelen riktig kreditering forklarer ikke latest_action. Med samme andel og tilfeldige feil blir resultatet 93, ikke 70. Hvilke krediteringer som blir feil, betyr alt.
2. latest_action gir nettopp utforskningens utfall, den eneste informasjonen om alternativet, til vanehandlingen. Den lærer hvor god vanen er, ikke om det andre er bedre. Resten er selvforsterkende innlåsing (myntkast i fase 1).
3. Fordelen over «none» kommer nesten bare fra fase 2, delvis fordi feil innlåsing i fase 1 blir riktig etter skiftet. Det er ikke læring av forsinket konsekvens.
4. Min forhåndsregistrerte fasit for K2 («virker fordi nåværende handling som regel er den som ga konsekvensen») er for enkel. Alternativet flere armer navnga, selvforsterkende dynamikk / selektiv stabilisering (A, B, C), bærer en stor del. Dette føres som motbevis mot Gitter, ikke mot armene.
5. Bonus: tilfeldige feil (agree_p) gir raskere omstilling etter skiftet (46 mot 41) men dårligere stabil fase (47 mot 52). Støy holder alternativet varmt.
