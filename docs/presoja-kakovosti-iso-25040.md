# Načrt presoje kakovosti DotaOps po ISO/IEC 25040

| Podatek | Vrednost |
| --- | --- |
| Projekt | DotaOps |
| Različica dokumenta | 1.0 |
| Datum priprave | 2. 12. 2026 |
| Stanje | Specifikacija pripravljena; meritve niso izvedene |
| Obseg | Izbrane karakteristike in podkarakteristike modela kakovosti izdelka ISO/IEC 25010:2023 |

## 1. Namen, obseg in postopek

Namen je pripraviti merljivo in ponovljivo presojo kakovosti DotaOps, ne pa
podati ocene trenutne kakovosti. Dokument pokriva izbiro modela in karakteristik,
specifikacijo metrik ter načrt merjenja. Izvajanje meritev in sklepna presoja
sta namenoma odložena.

DotaOps je spletna aplikacija za organizacijo Dota 2 turnirjev. Sestavljajo jo
Next.js/React/TypeScript uporabniški vmesnik, Spring Boot API ter Supabase
PostgreSQL. Med osrednjimi tokovi so javni prikaz turnirjev in rezultatov,
upravljanje ekip in prijav, organizatorsko upravljanje tekem, uvoz podatkov iz
OpenDota ter analitika. Rešitev uporablja avtentikacijo, vloge in RLS.

ISO/IEC 25010:2023 določa model kakovosti izdelka z devetimi karakteristikami
in pripadajočimi podkarakteristikami. Ta načrt je namerno omejen na štiri
karakteristike, ki so za navedeno uporabo najpomembnejše. Ne predstavlja
presoje vseh devetih karakteristik ali izjave o skladnosti s standardom.
Postopek sledi korakom presoje po ISO/IEC 25040: določitev zahtev in obsega,
specifikacija ter zasnova presoje, izvedba meritev in zaključek. Trenutni
dokument obravnava prve tri korake; izvedba in zaključek se opravita pozneje.

### Obseg izdelka za predlagano merjenje

- Javni ogled turnirjev, tekem in bracketov ter pravilnost prikazanih rezultatov.
- Kritični tok prijave ekipe in check-in.
- Javni API kataloga turnirjev pri določeni obremenitvi.
- Odziv uvoza na napake zunanjega ponudnika OpenDota.
- Dostop do zaščitenih funkcij in podatkov glede na vlogo/uporabnika ter
  omejevanje občutljivih podatkov v odgovorih API-ja.

Meritve naj se izvedejo samo v lokalnem ali namenskem testnem okolju z
dogovorjenimi testnimi računi in podatki. Produkcijska baza in produkcijske
storitve niso del načrtovanih destruktivnih ali obremenitvenih preizkusov.

## 2. Izbrane karakteristike in utemeljitev

| Karakteristika ISO/IEC 25010:2023 | Zakaj je pomembna za DotaOps |
| --- | --- |
| **Funkcionalna ustreznost** | Osrednja vrednost izdelka so uporabniški in organizatorski turnirski tokovi. Napačna prijava, rezultat ali napredovanje ekipe neposredno pokvari izid tekmovanja; nepopoln tok pa uporabniku prepreči izvedbo naloge. |
| **Učinkovitost delovanja** | Javni katalog in podatki turnirjev morajo ostati odzivni, zlasti ob povečanem obisku med turnirjem. Projekt že vsebuje opredeljen k6 profil za javni katalog, zato je mogoče meritve ponoviti in primerjati. |
| **Zanesljivost** | Aplikacija je odvisna od baze in zunanjega OpenDota API-ja. Prehodna napaka ponudnika ne sme povzročiti nedoslednih uvozov ali uporabniku nerazumljivega stanja. |
| **Varnost** | Aplikacija obdeluje račune, vloge, ekipe, prijave in rezultate. Napačna avtorizacija lahko razkrije zasebne podatke ali omogoči nedovoljene spremembe. Backend, Supabase RLS in pravila vlog so zato bistvene meje zaupanja. |

Izbrane karakteristike dopolnjujejo druga drugo: funkcionalna ustreznost
preverja, ali so zahtevana opravila pravilno podprta; učinkovitost preverja
odzivnost in zmogljivost pri dogovorjenem profilu; zanesljivost preverja
obnašanje ob napakah; varnost pa zaščito podatkov in operacij. Uporabnost,
vzdržljivost in prenosljivost so lahko predmet ločene presoje, vendar v tem
obsegu niso izbrane.

## 3. Metrike, kriteriji in načini merjenja

Mejne vrednosti spodaj so kriteriji za načrtovano presojo, ne izmerjene
vrednosti. ISO/IEC 25010 in ISO/IEC 25040 določata model oziroma postopek, ne
pa univerzalnih pragov za DotaOps. Kjer projekt nima potrjene uporabniške
zahteve ali SLA, je prag označen kot predlagani projektni kriterij in ga mora
ekipa potrditi pred izvedbo.

### 3.1 Funkcionalna ustreznost

#### M1 — Pokritost kritičnih zahtev (funkcionalna celovitost)

- **Metrika:** `100 × uspešno preverjene kritične trditve / vse vnaprej
  določene kritične trditve`.
- **Kriterij:** 100 % kritičnih trditev mora biti PASS; FAIL ali BLOCKED se ne
  šteje kot uspešno.
- **Način merjenja:** Pred testom zamrzniti kontrolni seznam pričakovanih
  rezultatov za (1) javni ogled turnirja, (2) prijavo ekipe/check-in in
  (3) prikaz bracketa. Vsako trditev preveriti po obstoječih black-box
  scenarijih iz funkcionalne dokumentacije; zabeležiti rezultat in dokazilo.
- **Ali meri izbrano podkarakteristiko?** Da. Delež pokritih kritičnih
  zahtev kaže, ali so v obsegu zahtevane funkcije dejansko prisotne in
  preverjene. Merilo ne ocenjuje priročnosti uporabniškega vmesnika.
- **Ali je izvedljiva na projektu?** Da. Projektna dokumentacija že opisuje
  uporabniške tokove in pričakovane rezultate, vendar je treba pred meritvijo
  poenotiti seznam zahtev in število trditev. Izvedba je mogoča ročno ali z
  avtomatiziranimi UI/API testi.
- **Podlaga za prag:** Kritični turnirski koraki ne smejo biti delno uspešni:
  manjkajoč korak pomeni, da uporabnik ne more dokončati opravila. Zato je za
  kritične trditve predlagan 100-odstotni kriterij. To je projektna odločitev,
  ne prag, predpisan z ISO.
- **Omejitev veljavnosti:** Rezultat velja samo za zamrznjen seznam zahtev.
  Ne meri popolnosti zahtev, ki niso bile vključene v kontrolni seznam.

#### M2 — Neskladja pri kritičnih rezultatih (funkcionalna pravilnost)

- **Metrika:** število preverjenih vrednosti, ki se ne ujemajo z referenčnimi
  testnimi podatki; dodatno se lahko izrazi kot
  `100 × neskladne vrednosti / vse primerjane vrednosti`.
- **Kriterij:** 0 neskladij oziroma 0 % pri vnaprej določenih rezultatih,
  zmagovalcih in napredovanju na testnem turnirju.
- **Način merjenja:** Uporabiti ponovljive demo/testne podatke; primerjati
  vrednosti v UI in API-ju z referenčnim zapisom. Primeri vključujejo rezultat
  tekem, zmagovalca in ekipe v naslednjem krogu. Referenčne vrednosti se
  določijo pred testom in se med merjenjem ne spreminjajo.
- **Ali meri izbrano podkarakteristiko?** Da, za omejeni nabor poslovnih
  rezultatov meri pravilnost izhodnih podatkov glede na dogovorjen oracle.
- **Ali je izvedljiva na projektu?** Da. DotaOps ima ponovljive demo podatke
  in dokumentiran black-box scenarij za preverjanje bracketa ter rezultatov.
  Potrebna je stabilna, namensko pripravljena testna baza.
- **Podlaga za prag:** Pri rezultatih turnirjev ni sprejemljivega odstopanja
  od referenčnih podatkov; ena napačna vrednost lahko spremeni razvrstitev ali
  napredovanje. Zato je kriterij nič neskladij. Prag je vezan na projektno
  tveganje in testne zahteve.
- **Omejitev veljavnosti:** Metrika preveri samo izbrane vrednosti in scenarije,
  ne vseh izračunov ali vseh kombinacij podatkov v sistemu.

### 3.2 Učinkovitost delovanja

#### M3 — 95. percentil trajanja zahteve (časovno obnašanje)

- **Metrika:** p95 trajanja HTTP zahtev za
  `GET /api/public/tournaments?page=0&size=20` v merjenem intervalu.
- **Kriterij:** p95 < 1.000 ms pri 20 sočasnih virtualnih uporabnikih (VU).
- **Način merjenja:** Ponoviti k6 stresni profil iz
  [`system-stress-test.md`](./system-stress-test.md) na lokalnem ali namenskem
  testnem okolju. Uporabiti enominutni stabilni interval pri 20 VU, zabeležiti
  p95, verzijo aplikacije, testno bazo in konfiguracijo. V tem dokumentu se
  test ne zažene.
- **Ali meri izbrano podkarakteristiko?** Da. p95 izraža časovno obnašanje
  večine zahtev in je manj občutljiv na posamezne skrajne vrednosti kot
  najdaljši odzivni čas.
- **Ali je izvedljiva na projektu?** Da. Projekt že dokumentira k6 profil za
  isti javni endpoint in način merjenja percentila.
- **Podlaga za prag:** Meja 1.000 ms je prevzeta iz obstoječega projekta
  stresnega testa, ki jo uporablja kot kriterij za p95. Gre za prag tega
  testnega profila, ne za produkcijski SLA ali splošno zahtevo standarda.
- **Omejitev veljavnosti:** Meritev velja za to pot, podatkovni nabor,
  konfiguracijo in obremenitev; ne predstavlja odzivnosti celotnega frontenda.

#### M4 — Najvišja sprejemljiva stopnja sočasnosti (kapaciteta)

- **Metrika:** največje število VU v zaporednem profilu, pri katerem so
  hkrati izpolnjeni vsi kriteriji stopnje: p95 < 1.000 ms, delež neuspešnih
  zahtev < 1 % in uspešnost preverjanj > 99 %.
- **Kriterij:** najmanj 20 VU izpolni vse tri kriterije po obstoječem profilu.
- **Način merjenja:** Izvesti stopnje 5, 10, 20, 40 in 80 VU po postopku v
  [`system-stress-test.md`](./system-stress-test.md); stopnjo razvrstiti kot
  sprejemljivo samo, če prestane vse tri kriterije. Uporabiti samo namensko
  testno okolje.
- **Ali meri izbrano podkarakteristiko?** Da. Metrika določi kapaciteto
  sistema po vnaprej določeni kombinaciji latence, uspešnosti in oblike
  odziva, ne zgolj števila zahtev.
- **Ali je izvedljiva na projektu?** Da. Projekt že vsebuje stopnje VU,
  trajanje, endpoint in k6 kriterije, zato je mogoče test ponoviti.
- **Podlaga za prag:** Prag 20 VU je izbran kot začetni projektni cilj, ker
  ga vsebuje obstoječi profil in ga predhodno stresno poročilo navaja kot
  najvišjo uspešno stopnjo. To je zgodovinski rezultat, ne jamstvo za trenutno
  različico ali dogovorjena produkcijska kapaciteta. Potrditev dejanske
  pričakovane obremenitve je priporočena pred končno presojo.
- **Omejitev veljavnosti:** Rezultat ne pomeni, da je sistem primeren za večje
  ali drugačne obremenitve. Obstoječe poročilo vsebuje prejšnji testni rezultat,
  vendar ta načrt ne ponavlja meritve in ne potrjuje trenutne različice.

### 3.3 Zanesljivost

#### M5 — Pravilno obvladane napake ponudnika (odpornost na napake)

- **Metrika:** `100 × pravilno obravnavani scenariji napake / vsi izvedeni
  scenariji napake`. Scenarij je pravilno obravnavan, če po izčrpanju
  konfiguriranih poskusov uvoz doseže dokumentirano končno stanje napake,
  napaka je zabeležena v zgodovini dogodkov, uvoz ne ostane napačno označen
  kot uspešen in ni delno/nepravilno shranjenih podatkov tekme.
- **Kriterij:** 100 % načrtovanih scenarijev napake prestane preverjanja;
  nič uvozov z napačnim stanjem ali delno potrjenimi podatki.
- **Način merjenja:** V integracijskem testu z nadzorovanim/mock OpenDota
  ponudnikom sprožiti vsaj timeout, odgovor 429 in strežniško napako 5xx.
  Preveriti končno stanje uvoza, dogodke, poskuse ponovitve in stanje
  normaliziranih tabel. V produkcijo se ne pošiljajo umetne napake.
- **Ali meri izbrano podkarakteristiko?** Da. Preverja, ali sistem nadaljuje
  nadzorovano delovanje in ohrani konsistentno stanje ob napaki odvisne
  storitve.
- **Ali je izvedljiva na projektu?** Da. OpenDota integracija in stanja
  `queued`, `processing`, `ready` in `error` so dokumentirani; odjemalec ima
  omejeno ponovno poskušanje. Potrebna sta testni mock in dostop do testnega
  podatkovnega stanja.
- **Podlaga za prag:** Uvoz je poslovno pomemben in prehodna napaka zunanje
  storitve ne sme ustvariti napačnega ali navidezno uspešnega rezultata.
  Zato mora vsak namensko pokrit način odpovedi prestati vse asercije.
  Prag izhaja iz zahtev po nadzorovani obravnavi napake, ne iz standarda.
- **Omejitev veljavnosti:** Testirane vrste napak ne zajamejo vseh omrežnih,
  podatkovnih ali infrastrukturnih okvar.

### 3.4 Varnost

#### M6 — Razkritje nedovoljenih podatkov v odgovorih (zaupnost)

- **Metrika:** število pojavitev polj ali vrednosti iz vnaprej določenega
  seznama nedovoljenih podatkov v odgovorih javnih oziroma za vlogo
  nedovoljenih API-jev. Seznam naj vključuje strežniške skrivnosti in interne
  surove podatke, kot so `raw_response`, `normalized_payload` in `raw_player`,
  kadar niso namenjeni odjemalcu.
- **Kriterij:** 0 pojavitev v vseh pregledanih odgovorih.
- **Način merjenja:** Z integracijskim/API testom zajeti JSON odgovore za
  določene javne in uporabniške endpoint-e; preveriti prepovedana imena polj
  ter znane testne skrivnosti. Uporabiti samo neškodljive testne vrednosti,
  nikoli pravih ključev ali poverilnic.
- **Ali meri izbrano podkarakteristiko?** Da, za določeni inventar podatkov
  neposredno preverja, ali odjemalec prejme zaupne ali interne podatke.
- **Ali je izvedljiva na projektu?** Da. Projektna dokumentacija določa, da
  surovi OpenDota podatki niso del javnih DTO-jev in da skrivnosti ostanejo
  na strežniški strani. Odzive je mogoče preveriti avtomatizirano.
- **Podlaga za prag:** Razkritje katerekoli nedovoljene skrivnosti ali
  surovega polja je varnostni incident, zato je prag nič. Izhodišče so
  projektna pravila o podatkih, ne statistična toleranca.
- **Omejitev veljavnosti:** Negativen rezultat dokazuje le odsotnost polj iz
  testnega inventarja v preverjenih endpoint-ih, ne pa odsotnosti vseh
  možnih razkritij.

#### M7 — Zavrnitev nepooblaščenih sprememb (integriteta)

- **Metrika:** delež nepooblaščenih poskusov spremembe, ki so zavrnjeni
  (`401` ali `403`) in za seboj ne pustijo spremembe poslovnega zapisa.
- **Kriterij:** 100 % načrtovanih nepooblaščenih poskusov mora biti zavrnjenih;
  število sprememb v bazi zaradi teh poskusov mora biti 0.
- **Način merjenja:** V namenski integracijski bazi z uporabniki različnih
  vlog izvesti negativne primere: anonimna zahteva do zaščitene operacije,
  igralec do organizatorske/admin operacije ter uporabnik do zapisa drugega
  lastnika. Pred in po vsakem poskusu primerjati relevantno stanje baze in
  odgovor API-ja. Vključiti backend avtorizacijo in, kjer velja, RLS.
- **Ali meri izbrano podkarakteristiko?** Da. Metrika preverja, da
  nepooblaščena identiteta ne more spremeniti zaščitenih podatkov.
- **Ali je izvedljiva na projektu?** Da. Projekt ima Supabase JWT,
  vloge, preverjanje lastništva v servisih in RLS; negativni primeri se lahko
  izvajajo z MockMvc ter PostgreSQL integracijskim profilom. Uporabi se
  namensko okolje, ne uporabnikova produkcijska baza.
- **Podlaga za prag:** Zaščita pred nedovoljeno spremembo je obvezna
  varnostna lastnost; toleranca ene uspešne nepooblaščene spremembe ni
  sprejemljiva. Kriterij temelji na pravilih dostopa projekta in tveganju za
  integriteto podatkov, ne na univerzalnem pragu ISO.
- **Omejitev veljavnosti:** Rezultat velja samo za testirane poti, vloge,
  lastniške kombinacije in vrste podatkov.

## 4. Povzetek specifikacije merjenja

| ID | Karakteristika | Podkarakteristika | Kriterij odločanja | Predvideni način |
| --- | --- | --- | --- | --- |
| M1 | Funkcionalna ustreznost | Funkcionalna celovitost | 100 % kritičnih trditev PASS | Black-box scenariji, zamrznjen kontrolni seznam |
| M2 | Funkcionalna ustreznost | Funkcionalna pravilnost | 0 neskladij pri referenčnih rezultatih | Primerjava UI/API s ponovljivimi testnimi podatki |
| M3 | Učinkovitost delovanja | Časovno obnašanje | p95 < 1.000 ms pri 20 VU | k6, javni katalog |
| M4 | Učinkovitost delovanja | Kapaciteta | najmanj 20 VU izpolni p95, napake in checks | k6, profil 5–80 VU |
| M5 | Zanesljivost | Odpornost na napake | 100 % nadzorovanih napak pravilno obravnavanih | Integracijski testi z mock OpenDota |
| M6 | Varnost | Zaupnost | 0 nedovoljenih polj/vrednosti | Pregled API JSON odgovorov |
| M7 | Varnost | Integriteta | 100 % zavrnjenih nedovoljenih sprememb; 0 sprememb baze | Negativni API/DB integracijski testi |

## 5. Načrt izvedbe in pravila poročanja

Pred izvedbo presoje je treba:

1. potrditi različico aplikacije, okolje, testno bazo in nabor testnih podatkov;
2. potrditi seznam kritičnih funkcionalnih trditev in varnostnih primerov;
3. določiti izvajalca, čas merjenja ter različice orodij;
4. preveriti, da se k6 in integracijski testi izvajajo samo proti namenskim
   testnim storitvam;
5. zapisati surove rezultate, konfiguracijo in morebitna odstopanja.

Vsaka metrika se poroča z izmerjeno vrednostjo, kriterijem, PASS/FAIL/BLOCKED,
različico aplikacije, okoljem in dokazilom. Test, ki se ni izvedel zaradi
manjkajočega predpogoja, je BLOCKED ali NOT RUN in se ne šteje kot PASS.
Odstopanja in omejitve se ohranijo v poročilu; pragov se po izvedbi ne
spreminja zato, da bi rezultat postal uspešen.

**Stanje meritev v tem dokumentu:** M1–M7 niso izmerjene. Niso bili zagnani
funkcionalni, obremenitveni, integracijski ali varnostni testi; številčne
vrednosti v specifikaciji so samo cilji odločanja.

## 6. Viri in povezave na projektno dokumentacijo

- ISO/IEC 25010:2023, *Systems and software engineering — Systems and
  software Quality Requirements and Evaluation (SQuaRE) — Product quality
  model*, uradni opis: [ISO](https://www.iso.org/standard/78176.html).
- ISO/IEC 25040, *Systems and software engineering — Systems and software
  Quality Requirements and Evaluation (SQuaRE) — Evaluation process*.
- [Pregled trenutnega stanja projekta](./project-current-state-overview.md).
- [Funkcionalni pregled in testni scenariji](./funkcionalni-pregled-in-testni-scenariji.md).
- [Sistemski stresni test javnega kataloga](./system-stress-test.md).
- [Poročilo obremenitvenega testa](./system-load-test-report.md).
- [Načrt in rezultati enotnih testov](./unit-test-plan.md).
- [README projekta](../README.md).

