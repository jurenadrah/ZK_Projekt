# Naloga 7 – Model kakovosti in specifikacija presoje (ISO/IEC 25040)

Projekt DotaOps · model ISO/IEC 25010:2023 (kakovost izdelka) · rezultati v [nalogi 8](porocilo-presoja-kakovosti-ISO-25040-DotaOps.md)

DotaOps organizatorju turnirjev Dota 2 omogoča prijave ekip, bracket, razpored, vnos rezultatov in analitiko. Izbrali smo tri značilnosti, pri katerih bi napaka najbolj neposredno ogrozila turnir ali njegove uporabnike:

- **Funkcionalna ustreznost**, ker je to razlog, da aplikacija obstaja. Če organizator ne more izpeljati turnirja, tega nobena druga lastnost ne nadomesti.
- **Varnost (security)**, ker aplikacija hrani račune, vloge in rezultate. Javni ključ Supabase je v brskalniku, zato podatke v bazi ščiti le RLS.
- **Vzdrževalnost**, ker projekt vzporedno razvija več študentov in vsak teden dobi nove funkcije. Od izbranih treh je edina, ki jo merimo neposredno na kodi, kar potrebujemo v nalogi 9.

Učinkovitosti delovanja nismo izbrali. Pričakujemo le nekaj deset hkratnih uporabnikov, obstoječi test k6 pa je pri 20 hkratnih uporabnikih izmeril p95 131 ms. Za zmožnost interakcije bi potrebovali testiranje z uporabniki, za zanesljivost pa daljše obratovanje v produkciji. Ker nimamo ne enega ne drugega, ju ne bi mogli zanesljivo oceniti. Za vsako značilnost izberemo eno podznačilnost in eno metriko. Značilnost je izpolnjena, če njena metrika doseže prag. Pragov po merjenju ne spreminjamo, odstopanja od načrta pa zapišemo v poročilo naloge 8.

| Značilnost → podznačilnost | Metrika in prag | Merilna metoda | Zakaj meri podznačilnost | Osnova praga |
|---|---|---|---|---|
| Funkcionalna ustreznost → popolnost | **M1:** izvedljivi primeri uporabe / vsi primeri v diagramu (23); **≥ 90 %** | Za vsak primer iz `docs/reports/DotaOps_UseCase.png` sledimo poti stran → endpoint → dejanje. Primer šteje, če ga lahko izvede vsak akter, ki je z njim povezan. | Popolnost je delež obljubljenih funkcij, ki dejansko obstajajo. Diagram je naš dogovor o obsegu. | Dopustimo največ 2 manjkajoča primera od 23. Če jih manjka več, dogovorjeni obseg ni dosežen. |
| Varnost → zaupnost | **M2:** tabele v shemi `public` z vklopljenim RLS / vse tabele v `public`; **100 %** | Ena poizvedba SQL nad `pg_class.relrowsecurity`. Rezultat potrdimo z branjem prek javnega ključa. | Shema `public` je prek Supabase REST API dosegljiva vsakomur, ki ima javni ključ. Tabela brez RLS je zato berljiva brez prijave. | Za razkritje podatkov zadostuje že ena odprta tabela. Supabase priporoča RLS na vseh tabelah izpostavljene sheme. |
| Vzdrževalnost → analizljivost | **M3:** metode s ciklomatsko kompleksnostjo (CC) ≤ 10 / vse metode; **≥ 95 %** | Orodje CK 0.7.0 izračuna CC za vsako metodo v `backend/src/main/java`. | CC šteje neodvisne poti skozi metodo. Več poti pomeni težje branje in več primerov, ki jih mora razvijalec razumeti. | Meja 10 je McCabejeva in hkrati SEI meja nizkega tveganja. Delež 95 % dopušča nekaj validacijskih metod z veliko pogoji. |

Viri: McCabe, *A Complexity Measure*, IEEE TSE, 1976; SEI, *C4 Software Technology Reference Guide*, 1997; dokumentacija Supabase, *Row Level Security*.
