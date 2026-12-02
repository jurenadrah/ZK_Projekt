# DotaOps – načrt presoje kakovosti po ISO/IEC 25040

**Datum:** 2. 12. 2026
**Model kakovosti:** ISO/IEC 25010:2023 (kakovost izdelka)
**Merila:** po vzoru ISO/IEC 25023 (oznake merila so navedene v oklepaju, kjer metrika izhaja iz standardnega merila)
**Stanje:** pripravljene so specifikacija, zasnova in validacija metrik. Meritve še niso bile izvedene.

## 1. Postopek ISO/IEC 25040 in obseg tega dokumenta

ISO/IEC 25040 razdeli presojo na pet aktivnosti. Ta dokument pokrije prve tri. Četrta in peta sledita v naslednji nalogi.

| # | Aktivnost ISO/IEC 25040 | Kje v dokumentu | Stanje |
| --- | --- | --- | --- |
| 1 | Določitev zahtev presoje (namen, deležniki, izdelek, profil kakovosti) | pogl. 2, 3 | ✅ |
| 2 | Specifikacija presoje (merila, kriteriji odločanja) | pogl. 4 | ✅ |
| 3 | Zasnova presoje (način in okolje merjenja, orodja) | pogl. 4, 6 | ✅ |
| 4 | Izvedba presoje (meritve, primerjava s kriteriji) | – | ⏳ naslednja naloga |
| 5 | Zaključek presoje (poročilo, priporočila) | – | ⏳ naslednja naloga |

## 2. Zahteve presoje

### 2.1 Namen presoje

S presojo želimo ugotoviti, ali je DotaOps pripravljen za izvedbo pravega spletnega turnirja s 16 ekipami. Preverjamo, ali so izračuni turnirja pravilni, ali je aplikacija dovolj hitra in zanesljiva pri pričakovani obremenitvi in ali so podatki ter organizatorske pravice ustrezno zaščiteni. Rezultat je odločitev **pripravljen / pripravljen s pogoji / ni pripravljen** in seznam izboljšav po prioriteti.

### 2.2 Predmet presoje

| Del | Tehnologija | V obsegu |
| --- | --- | --- |
| Backend API | Spring Boot 4, Java 21, JdbcTemplate, Spring Security | da |
| Frontend | Next.js 16, React 19 (lokalno in na Vercelu) | da |
| Baza | Supabase PostgreSQL, 34 Flyway migracij, RLS | da |
| Zunanje storitve | OpenDota, Steam, Supabase Auth/Storage | samo odziv DotaOps na njihovo nedelovanje |

### 2.3 Deležniki in njihove potrebe

| Deležnik | Ključna potreba | Povezana karakteristika |
| --- | --- | --- |
| Organizator turnirja | pravilen bracket, standings in rezultati, uvoz tekem | funkcionalna ustreznost, zanesljivost |
| Kapetan / igralec | prijava ekipe, check-in, varni osebni podatki | varnost, funkcionalna ustreznost |
| Gledalec (anonimen) | hiter javni prikaz turnirja med tekmovanjem | učinkovitost delovanja, razpoložljivost |
| Administrator | nadzor vlog, revizijska sled, sync herojev | varnost (odgovornost) |
| Razvojna ekipa | merljivi cilji in prednostni seznam izboljšav | vse |

## 3. Izbira karakteristik kakovosti

### 3.1 Profil kakovosti

ISO/IEC 25010:2023 določa devet karakteristik. Vsaki smo dodelili pomembnost za DotaOps:

| Karakteristika (25010:2023) | Pomembnost | Izbrana | Kratka utemeljitev |
| --- | --- | --- | --- |
| **Funkcionalna ustreznost** | visoka | ✅ | Napačen bracket ali rezultat neposredno odloči napačnega zmagovalca. |
| **Učinkovitost delovanja** | visoka | ✅ | Pretekli testi so pokazali prekoračene mejne vrednosti. |
| **Zanesljivost** | visoka | ✅ | Turnir poteka ob določenem času. Aplikacija je odvisna od treh zunanjih storitev. |
| **Varnost** | visoka | ✅ | Večvlogovni sistem z javnimi in zasebnimi podatki. |
| Vzdrževalnost | srednja | ✗ | Pomembna za ekipo, ne za uporabnika med turnirjem. Delno je že pokrita s poročilom o testiranju enot (JaCoCo). |
| Interakcijska zmožnost (prej uporabnost) | srednja | ✗ | Zahteva teste z uporabniki. Delno je pokrita s funkcionalnimi scenariji. |
| Združljivost | nizka | ✗ | Integracije z OpenDota in Steam so obravnavane pod zanesljivostjo (odpornost na napake). |
| Prilagodljivost (prej prenosljivost) | nizka | ✗ | Docker in namestitvena navodila so bila že pregledana v prejšnji nalogi. |
| Varnost uporabe (*safety*) | nizka | ✗ | Programska oprema ne more povzročiti fizične škode ali škode zdravju. |

### 3.2 Utemeljitev izbranih karakteristik

**1. Funkcionalna ustreznost.** Jedro DotaOps so pravila turnirja: prijave, check-in, skupine, standings, single-elimination bracket, napredovanje zmagovalca in rezultati serij. Pri teh funkcijah je vsaka napaka vidna in nepopravljiva za udeležence. Če zmagovalca napačno premaknemo v naslednji krog, je turnir pokvarjen. Pregled stanja projekta (`docs/project-current-state-overview.md`) poleg tega navaja več backend funkcij, ki še nimajo uporabniškega vmesnika (join requests, obvestila, Steam logout, OpenDota sync, dashboard). Zato je smiselno meriti tudi popolnost. Register funkcionalnih napak ima še tri odprte ugotovitve (FN-002 do FN-004).

**2. Učinkovitost delovanja.** Gledalci med turnirjem množično osvežujejo javni prikaz (live polling skupin, bracketa in tekem). Obremenitveni test z Locustom je pri 50 uporabnikih izmeril p95 = 3100 ms in 14,4 zahtev/s. Stresni test s k6 je mejo postavil pri 20 VU. Kot verjetno ozko grlo je naveden bazen 3 povezav HikariCP do Supabase v regiji eu-west-1. Karakteristika ima torej znan problem in jo je smiselno meriti ponovno.

**3. Zanesljivost.** Aplikacija je odvisna od Supabase (baza, Auth, Storage), OpenDota in Steam. Zasnova vsebuje mehanizme, ki jih je treba preveriti: časovne omejitve in ponovne poskuse OpenDota klienta, statusni avtomat uvoza tekem (`queued → processing → ready/error`), outbox za obvestila s tremi poskusi in asinhroni refresh analitike, ki ob napaki ne pokvari uvoza. Turnir se izvaja ob vnaprej določenem času, zato je izpad aplikacije v tem času neposredna škoda.

**4. Varnost.** Sistem ima vloge anonimni obiskovalec, igralec/kapetan, organizator in administrator. Avtorizacija je na več mestih: `SecurityConfig`, preverjanje lastništva v servisih (`TournamentRepository.canManage`) in RLS v Supabase. Del `/api/organizer/tournaments/**` je v `SecurityConfig` namenoma samo `authenticated()`. Če servis pozabi preveriti pravico, lahko en organizator spreminja turnir drugega. Sistem obdeluje osebne podatke (e-pošta, Steam ID, avatarji) in podpira dva načina prijave (Supabase JWT, Steam piškotek).

### 3.3 Uteži za skupno oceno

| Karakteristika | Utež |
| --- | --- |
| Funkcionalna ustreznost | 0,30 |
| Varnost | 0,25 |
| Zanesljivost | 0,25 |
| Učinkovitost delovanja | 0,20 |

Funkcionalna ustreznost ima največjo utež, ker brez pravilnih izračunov ostale karakteristike nimajo vrednosti. Učinkovitost ima najmanjšo, ker se počasnost uporabnikom pozna, ne povzroči pa napačnih podatkov.

## 4. Metrike, kriteriji odločanja in način merjenja

### 4.1 Lestvica odločanja

Vsaka metrika ima tri razrede:

- **Ciljno (C):** vrednost, ki jo želimo doseči.
- **Sprejemljivo (S):** izdelek se lahko uporabi, potrebna je izboljšava v naslednji iteraciji.
- **Nesprejemljivo (N):** izdelek za ta vidik ni pripravljen.

Metrike, označene z ⚑, so **izločilne**. Rezultat N pri njih pomeni oceno »ni pripravljen« ne glede na ostale rezultate.

Ocena podkarakteristike je najslabši razred njenih metrik. Ocena karakteristike je:

- **ustreza**, če so vse podkarakteristike C ali S in je vsaj polovica C;
- **delno ustreza**, če ima N samo ena neizločilna metrika;
- **ne ustreza** v vseh drugih primerih.

### 4.2 Funkcionalna ustreznost

| ID | Podkarakteristika | Metrika in formula | C | S | N | Način merjenja |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | Funkcionalna popolnost | **Pokritost funkcij** (FCp-1-G): `X = 1 − A/B`. B = število funkcij v osnovnem seznamu zahtev. A = funkcije, ki niso implementirane od konca do konca (backend **in** UI). Ločeno za jedrne funkcije (turnirski tok) in za vse funkcije. | jedro 100 %, vse ≥ 90 % | jedro 100 %, vse ≥ 75 % | jedro < 100 % ali vse < 75 % | Sledljivostna matrika: osnova je diagram primerov uporabe (`docs/reports/DotaOps_UseCase.png`) in `funkcionalni-pregled-in-testni-scenariji.md`. Za vsako funkcijo preverimo kontroler, adapter v `frontend/src/lib/` in UI pot. Funkcijo štejemo za implementirano, če jo lahko ročno izvedemo v lokalni namestitvi z demo podatki (`scripts/seed-demo.ps1`). |
| M2 ⚑ | Funkcionalna pravilnost | **Pravilnost turnirskih izračunov** (FCr-1-G): `X = 1 − A/B`. B = število referenčnih testnih primerov z znanim pričakovanim izidom. A = primeri z napačnim izidom. Primeri: bracket za 4, 5, 8, 13 in 16 ekip (bye), napredovanje zmagovalca, standings s tiebreakerji, validacija rezultata Bo1/Bo3/Bo5. | 100 % | 100 % | < 100 % | Pred izvedbo pripravimo tabelo vsaj 30 primerov z ročno izračunanim pričakovanim izidom (orakelj). Primere izvedemo prek API-ja (MockMvc / `ApiFlowIntegrationTest`, PostgreSQL v CI) in izid primerjamo z orakljem. |
| M3 | Funkcionalna pravilnost | **Pravilnost analitike:** delež preverjenih agregatov (K/D/A, GPM, XPM, win rate, število iger), ki se ujemajo z ročnim izračunom iz OpenDota podatkov za vzorec 20 uvoženih tekem. Dovoljeno odstopanje zaradi zaokroževanja je ±0,01. | 100 % | ≥ 98 % | < 98 % | 20 tekem uvozimo prek `POST /api/match-imports`, izvedemo `POST /api/admin/analytics/refresh`, nato primerjamo `GET /api/public/analytics/*` z izračunom v preglednici iz OpenDota `GET /matches/{id}`. |
| M4 | Funkcionalna pravilnost | **Odprte funkcionalne napake po kritičnosti** v registru funkcionalnih napak. | 0 visokih, 0 srednjih | 0 visokih, ≤ 2 srednji | ≥ 1 visoka ali > 2 srednji | Štetje v `docs/register-funkcionalnih-napak.xlsx` na dan presoje, po ponovni izvedbi FT-01–FT-03 in testov Playwright. |

### 4.3 Učinkovitost delovanja

Skupni pogoji za M5–M8: lokalni backend s **Supabase bazo v oblaku** (ne H2). Scenarij je obstoječi Locust scenarij anonimnega gledalca (`scripts/locust-loadtest/locustfile.py`, 16 javnih endpointov, čas razmisleka 1–3 s), z 1 min naraščanja, 8 min stabilne faze pri 50 uporabnikih in 1 min zmanjševanja. Konfiguracija aplikacije (velikost bazena, JVM) se zapiše v poročilo.

| ID | Podkarakteristika | Metrika in formula | C | S | N | Način merjenja |
| --- | --- | --- | --- | --- | --- | --- |
| M5 | Časovna učinkovitost | **p95 odzivnega časa API** (PTb-1-G/PTb-2-G) v stabilni fazi pri 50 sočasnih uporabnikih, za vse zahteve skupaj in najslabši posamezni endpoint. | skupaj ≤ 500 ms, endpoint ≤ 1000 ms | skupaj ≤ 1000 ms, endpoint ≤ 1500 ms | nad S | Locust CSV (`--csv`), p95 iz `*_stats.csv`; stabilna faza se izreže iz `*_stats_history.csv` (`analyze.py`). |
| M6 | Časovna učinkovitost | **Largest Contentful Paint (LCP)** strani `/`, `/turnirji` in `/turnirji/[slug]` na produkcijski namestitvi (Vercel), mediana 5 zagonov, mobilni profil. | ≤ 2,5 s | ≤ 4,0 s | > 4,0 s | Lighthouse CLI (`npx lighthouse <url> --preset=perf --output=json`, privzeta mobilna emulacija), 5 zagonov na stran. |
| M7 | Izkoriščenost virov | **Povprečna CPU in največji pomnilnik backend procesa** (PRu-1-G, PRu-2-G) v stabilni fazi ter **rast pomnilnika** (zadnji 2 min / prvi 2 min). | CPU ≤ 50 %, pomnilnik ≤ 512 MB, rast ≤ 5 % | CPU ≤ 70 %, pomnilnik ≤ 768 MB, rast ≤ 10 % | nad S | Obstoječa skripta `scripts/locust-loadtest/monitor-backend.ps1` (vzorčenje na 5 s, working set in CPU kot delež stroja). Hkrati se beleži zasedenost bazena HikariCP (če je izpostavljen `/actuator/metrics`, sicer prek DEBUG dnevnika Hikari). |
| M8 | Zmogljivost | **Največje število sočasnih uporabnikov** (PCa-2-G), pri katerem stopnja še izpolni: p95 ≤ 1000 ms in napake ≤ 1 %. Poleg tega **prepustnost** (PCa-1-G) na tej stopnji. | ≥ 100 VU in ≥ 40 zahtev/s | ≥ 50 VU in ≥ 20 zahtev/s | < 50 VU | Obstoječi stopničasti k6 test `scripts/k6-public-tournaments-stress.js` (5 → 10 → 20 → 40 → 80 VU), razširjen s stopnjo 100 VU; meja = najvišja zaporedna stopnja, ki ustreza. |

### 4.4 Zanesljivost

| ID | Podkarakteristika | Metrika in formula | C | S | N | Način merjenja |
| --- | --- | --- | --- | --- | --- | --- |
| M9 | Brezhibnost (*faultlessness*) | **Delež odpovedi v 30-minutnem mešanem testu (soak):** `X = A/B`. A = odgovori HTTP 5xx in zapisi `Unexpected server error` v dnevniku. B = vse zahteve. Scenarij: 40 anonimnih gledalcev in 5 avtenticiranih organizatorjev (urejanje urnika, vnos rezultatov, branje uvozov). | 0 % | ≤ 0,1 % | > 0,1 % | Locust (razširjen locustfile z avtenticiranim uporabnikom in testnim JWT za lokalno okolje), štetje 5xx iz CSV in `grep "Unexpected server error"` po dnevniku backenda. |
| M10 | Razpoložljivost | **Razpoložljivost produkcijske namestitve** (RAv-1-G): `X = čas delovanja / čas opazovanja`. Za delujoče štejemo, če `GET /actuator/health` vrne `UP` (vključuje preverjanje DataSource) **in** frontend `/turnirji` vrne HTTP 200, oboje v 10 s. | ≥ 99,5 % | ≥ 99,0 % | < 99,0 % | Zunanji nadzor (npr. UptimeRobot ali GitHub Actions `schedule`) vsakih 5 min, 14 dni zapored, vključno z vsaj enim izvedenim turnirjem v tem času. |
| M11 ⚑ | Odpornost na napake | **Delež obvladanih vbrizganih napak** (RFt-1-G): `X = A/B`. B = število scenarijev vbrizganih napak. A = scenariji, pri katerih (a) ni neobdelane izjeme ali HTTP 500, (b) se uporabniku vrne nadzorovana napaka z `errorCode`, (c) nepovezane funkcije delujejo naprej in (d) ni okvarjenih podatkov. Scenariji: OpenDota timeout, 5xx, 429 in neveljaven JSON; Steam API nedosegljiv; Supabase Storage nedosegljiv; padec povezave z bazo med vnosom rezultata; napaka refresha analitike po uvozu. | 100 % | ≥ 90 %, brez okvare podatkov | < 90 % ali kakršnakoli okvara podatkov | Za HTTP storitve: lažni strežnik (WireMock ali lasten `mock-*-server.mjs` po vzoru frontend testov) z nastavitvijo `OPENDOTA_API_BASE_URL`. Za bazo: Toxiproxy ali ustavitev lokalnega PostgreSQL kontejnerja. Za vsak scenarij se preveri odgovor API, stanje `match_imports`/`match_games` in delovanje `GET /api/public/tournaments`. |
| M12 | Obnovljivost | **Čas okrevanja** (RRe-1-G): čas od ponovne vzpostavitve odvisne storitve (baza) ali ponovnega zagona backenda do prvega uspešnega odgovora `GET /api/public/tournaments` ter **izgubljena obvestila** v outboxu (zapisi `queued`, ki po okrevanju niso `delivered` ali v ponovnem poskusu). | ≤ 30 s, 0 izgubljenih | ≤ 60 s, 0 izgubljenih | > 60 s ali ≥ 1 izgubljeno | Skripta, ki vsako sekundo kliče endpoint in zabeleži čase; prekinitev baze kot pri M11; pred prekinitvijo se ustvari 10 outbox zapisov in nato se zažene `POST /api/admin/notifications/outbox/process`. Pet ponovitev, poroča se mediana in največja vrednost. |

### 4.5 Varnost

| ID | Podkarakteristika | Metrika in formula | C | S | N | Način merjenja |
| --- | --- | --- | --- | --- | --- | --- |
| M13 ⚑ | Zaupnost | **Obvladljivost dostopa** (SCo-1-G): `X = A/B`. B = vse kombinacije (zaščiten endpoint × vloga brez pravice), vključno z »organizator A na turnirju organizatorja B« in »kapetan ekipe A na ekipi B«. A = kombinacije, ki pravilno vrnejo 401/403/404 brez razkritja podatkov. | 100 % | 100 % | < 100 % | Samodejni test: seznam endpointov se pridobi iz `RequestMappingHandlerMapping` (zagon aplikacije v testnem profilu), za vsakega in vsako vlogo se pošlje zahteva z MockMvc in testnimi JWT. Matrika pričakovanih pravic se pripravi ročno iz `SecurityConfig` in servisnih pravil. Dodatno: neposreden Supabase REST klic z anon ključem na zasebne tabele mora vrniti 0 vrstic (razširitev `DatabasePolicyIntegrationTest`). |
| M14 | Zaupnost | **Uhajanje občutljivih polj v javnih odgovorih:** število javnih (`/api/public/**`) in drugih uporabniških odgovorov, ki vsebujejo prepovedana polja (`raw_response`, `normalized_payload`, `raw_player`, `email`, `steam_api_key`, sledi sklada). | 0 | 0 | ≥ 1 | Skripta prebere odgovore vseh javnih endpointov na demo podatkih in rekurzivno išče prepovedana imena polj. Iz OWASP ZAP pasivnega pregleda se upoštevajo opozorila »Information Disclosure«. |
| M15 | Celovitost | **Preprečevanje nepooblaščenih ali neveljavnih sprememb** (SIn-1-G): `X = A/B`. B = testni primeri zlonamernih ali neveljavnih vnosov (IDOR pri `PUT/POST` na tuj turnir ali ekipo, neveljaven rezultat serije, prekoračen roster, SQL injection v filtrih analitike, masovna dodelitev polja `role` v profilu). A = primeri, ki so zavrnjeni **in** pri katerih se stanje baze ni spremenilo. | 100 % | 100 % | < 100 % | Integracijski testi na PostgreSQL (CI job) s primerjavo stanja tabel pred in po zahtevi. OWASP ZAP aktivni pregled na lokalni namestitvi z avtenticiranim kontekstom. |
| M16 | Odgovornost (*accountability*) | **Popolnost revizijske sledi** (SAc-1-G): `X = A/B`. B = izvedena kritična dejanja (objava ali arhiviranje turnirja, odobritev ali zavrnitev prijave, vnos ali sprememba rezultata, napredovanje v bracketu, sprememba vloge, refresh analitike, sync herojev). A = dejanja, za katera obstaja zapis z akterjem, časom, entiteto in vrsto dejanja v `audit_log` oziroma `match_advancement_audit_logs`. | 100 % | ≥ 90 % (manjkajo le nekritična polja) | < 90 % | Vsako dejanje se izvede enkrat prek API-ja, nato se preveri `GET /api/admin/audit` in SQL poizvedba po tabelah. |
| M17 | Avtentičnost | **Zavrnitev neveljavnih poverilnic** (SAu-1-G): delež zavrnjenih ponarejenih ali neveljavnih žetonov. Primeri: napačen podpis, `alg=none`, potekel `exp`, prihodnji `nbf`, napačen `iss`, napačen `aud`, neveljaven `sub`, ponarejen ali potekel Steam piškotek, vloga v JWT metapodatkih, ki se razlikuje od vloge v bazi. | 100 % | 100 % | < 100 % | Razširitev `SupabaseJwtVerifierTest` in `SupabaseJwtAuthenticationFilterTest` s tabelo primerov ter MockMvc test, ki pričakuje 401 in ne uporabi vloge iz žetona. |
| M18 | Odpornost (*resistance*) | **Znane ranljivosti v odvisnostih** s CVSS ≥ 7,0 (High/Critical) ter **učinkovitost omejevanja zahtev**: delež zahtev nad omejitvijo na `POST /api/match-imports` in Steam auth, ki vrnejo HTTP 429. | 0 High/Critical, 100 % | 0 Critical, ≤ 2 High z utemeljitvijo, 100 % | ≥ 1 Critical ali < 100 % | `npm audit --omit=dev --json` (frontend), OWASP Dependency-Check Maven vtičnik (backend); skripta, ki v enem časovnem oknu pošlje `maxRequests + 10` zahtev in prešteje odgovore 429. |

## 5. Validacija metrik

Za vsako metriko smo preverili tri vprašanja:

- **Veljavnost:** ali res meri izbrano podkarakteristiko?
- **Izvedljivost:** ali jo lahko na DotaOps izmerimo z obstoječimi viri?
- **Izvor meje:** na čem temelji mejna vrednost?

### 5.1 Funkcionalna ustreznost

| ID | Veljavnost | Izvedljivost | Izvor mejne vrednosti |
| --- | --- | --- | --- |
| M1 | **Da, z omejitvijo.** Meri razmerje med zahtevanimi in razpoložljivimi funkcijami, kar ustreza definiciji popolnosti. Rezultat je odvisen od kakovosti osnovnega seznama, zato je seznam zamrznjen pred merjenjem. Funkcija šteje le, če je dosegljiva iz UI: backend endpoint brez vmesnika za uporabnika ne obstaja. | **Da.** Seznam funkcij obstaja (diagram primerov uporabe, funkcionalni pregled). Pregled stanja projekta že navaja nepovezane dele. Ročni pregled vzame približno 3 ure. | Jedrni turnirski tok mora biti popoln (100 %), ker je to namen aplikacije. 90 % za vse funkcije dopušča odlog nekaj pomožnih funkcij (npr. obvestila). Pod 75 % manjka vsaka četrta funkcija, kar ne ustreza več opisu izdelka v README. |
| M2 | **Da.** Neposredno meri, ali so rezultati pravilni, z neodvisnim orakljem. Število uspešnih obstoječih testov tega ne bi merilo, ker testi lahko preverjajo napačno pričakovanje. Zato so pričakovani izidi izračunani ročno in neodvisno od kode. | **Da.** API za bracket, rezultate in standings obstaja. PostgreSQL integracijski testi tečejo v CI. Priprava oraklja je glavni strošek, približno 30 primerov. | Pri izračunih, ki določijo zmagovalca, ni sprejemljive stopnje napak. En napačen bracket uniči turnir, zato sta C in S enaka (100 %) in je metrika izločilna. |
| M3 | **Da.** Preverja pravilnost izpeljanih podatkov. Ne preverja pravilnosti OpenDota podatkov samih, kar je izven obsega. | **Da, z omejitvijo.** OpenDota je javen API z omejitvijo zahtev (brez ključa okrog 60 zahtev/min). 20 tekem je znotraj omejitve. Potreben je admin račun za refresh. | Toleranca ±0,01 pokrije zaokroževanje decimalnih vrednosti (KDA, win rate). 98 % dopušča posamezno odstopanje, ki ga je mogoče pojasniti (npr. igralec brez `account_id`). Pod tem gre za sistematično napako agregacije. |
| M4 | **Delno.** Število odprtih napak je posreden kazalnik pravilnosti, ker je odvisen od obsega testiranja. Zato je samo dopolnilo k M2 in M3, ne glavna metrika. | **Da.** Register s klasifikacijo kritičnosti že obstaja in se vodi. | Razredi kritičnosti iz obstoječega registra. Merila za zaprtje iz poročila o funkcionalnih napakah: visoka napaka blokira izdajo. Dve srednji sta zgornja meja za eno iteracijo popravkov. |

### 5.2 Učinkovitost delovanja

| ID | Veljavnost | Izvedljivost | Izvor mejne vrednosti |
| --- | --- | --- | --- |
| M5 | **Da.** p95 meri odzivni čas, ki ga doživi večina uporabnikov, in je manj občutljiv na posamezne izstopajoče vrednosti kot maksimum. Povprečje bi skrilo rep porazdelitve. Merjenje na Supabase v oblaku (ne H2) je nujno, ker je ozko grlo pri bazi. Prejšnji test na H2 (p95 = 5 ms) za to podkarakteristiko ni bil veljaven. | **Da.** Locust scenarij, skripta za analizo in demo podatki že obstajajo. Test je že bil izveden (p95 = 3100 ms), kar dokazuje, da metrika loči med ustreznim in neustreznim stanjem. | 1000 ms je Nielsenova meja, do katere uporabnik ohrani tok misli. Ista meja je bila uporabljena v prejšnjih testih, zato so rezultati primerljivi. 500 ms je cilj, ker en zaslon kliče več endpointov in se časi seštevajo. |
| M6 | **Da.** LCP meri, kdaj uporabnik vidi glavno vsebino, kar je časovna učinkovitost z vidika uporabnika. Pokrije tudi frontend, ki ga M5 ne meri. | **Da.** Produkcijski URL obstaja (Vercel), Lighthouse je brezplačen. Omejitev: laboratorijska meritev in ne terenski podatki (CrUX), zato se izvede 5 zagonov in poroča mediana. | Pragovi so Googlovi Core Web Vitals: »dobro« ≤ 2,5 s, »potrebna izboljšava« ≤ 4,0 s, »slabo« > 4,0 s. |
| M7 | **Da.** Meri porabo virov pri določeni obremenitvi. Rast pomnilnika v stabilni fazi kaže uhajanje virov. **Pomanjkljivost:** CPU kot delež celotnega stroja je odvisen od strojne opreme, zato se zapiše specifikacija stroja in se primerjajo le meritve na istem stroju. | **Da.** Skripta `monitor-backend.ps1` že obstaja in je bila uporabljena (339 → 340 MB). Hikari metrike zahtevajo dodatno izpostavitev `metrics` v `management.endpoints.web.exposure.include` samo v testnem profilu. | 512 MB je pogosta omejitev pomnilnika manjših kontejnerjev in brezplačnih paketov gostovanja. 768 MB pušča prostor za JVM metaspace. 70 % CPU je običajna meja rezerve pri načrtovanju zmogljivosti, nad njo latenca nelinearno narašča. Rast 5–10 % loči normalno ogrevanje JVM od uhajanja. |
| M8 | **Da.** Neposredno meri največjo obremenitev, pri kateri so zahteve še izpolnjene, kar je definicija zmogljivosti. | **Da.** k6 skripta s stopnjami obstaja in je bila izvedena (meja 20 VU). Dodati je treba stopnjo 100 VU. | Ocena pričakovane obremenitve: turnir s 16 ekipami po 5 igralcev (80) in organizatorji, od tega jih je hkrati aktivnih približno polovica, ter gledalci. To daje okrog 50 sočasnih uporabnikov za S. Dvakratna rezerva (100) je C. 20 zahtev/s izhaja iz 50 uporabnikov s povprečno 2 s razmisleka in je enak kriteriju K4 iz prejšnjega poročila. |

### 5.3 Zanesljivost

| ID | Veljavnost | Izvedljivost | Izvor mejne vrednosti |
| --- | --- | --- | --- |
| M9 | **Da.** Meri pojav odpovedi pri normalni uporabi, kar je definicija brezhibnosti. Izbrani so 5xx in neobdelane izjeme, ker 4xx pomenijo pravilno zavrnjene zahteve. Daljši test (30 min) zajame tudi napake, ki nastanejo s časom. **Omejitev:** odkrije le napake na poteh, ki jih scenarij izvaja. | **Da, z dodatnim delom.** Locust obstaja, za avtenticiran del je treba dodati uporabnika s testnim JWT. Lokalno okolje uporablja CI-kompatibilen `SUPABASE_JWT_SECRET`, zato lahko podpisujemo testne žetone. | 0,1 % pomeni največ 1 odpoved na 1000 zahtev. To je strožje kot 1 % iz obremenitvenega testa, ker gre tu za normalno obremenitev, pri kateri odpovedi ne bi smelo biti. |
| M10 | **Da.** Neposredno meri delež časa, ko je sistem dosegljiv. Uporaba `/actuator/health` (vključuje DataSource) namesto `/api/health` je nujna, ker `/api/health` vrne `ok` tudi, ko baza ne deluje, kar bi razpoložljivost precenilo. | **Da, z omejitvijo.** Brezplačno orodje za nadzor zadošča. Omejitev: brezplačni Supabase projekt se po 7 dneh nedejavnosti zaustavi, kar je dejanski vir nerazpoložljivosti in ga je treba v poročilu prikazati, ne izločiti. | 99,0 % = največ 3,4 h izpada v 14 dneh, kar je realno na brezplačnih paketih brez SLA (Vercel Hobby, Supabase Free). 99,5 % je cilj za čas turnirja. Višji cilj (99,9 %) bi zahteval plačljive pakete in ni sorazmeren s študijskim projektom. |
| M11 | **Da.** Meri, ali sistem ob napaki komponente ohrani delovanje, kar je definicija odpornosti. Scenariji so izpeljani iz dokumentiranih obljub zasnove (retry, statusi uvoza, asinhroni refresh), zato preverjajo dejanske zahteve in ne naključnih napak. | **Da.** OpenDota URL je nastavljiv prek okolja, kar omogoča lažni strežnik. Projekt že uporablja lažne strežnike v frontend testih. Lokalni PostgreSQL v Dockerju se lahko ustavi. | Okvara podatkov je vedno N, ker je nepovratna. 90 % dopušča en neobdelan scenarij (npr. Storage), če ne povzroči okvare podatkov. Izločilna je, ker padec OpenDota med turnirjem ne sme ustaviti vnosa rezultatov. |
| M12 | **Da.** Meri čas vrnitve v delujoče stanje in ohranitev podatkov, kar sta obe sestavini obnovljivosti. Outbox je izbran, ker je edini trajni čakalni mehanizem v sistemu. | **Da.** Merjenje s preprosto skripto. Outbox endpoint za admina obstaja. | 30 s je `connection-timeout` HikariCP (`DB_POOL_CONNECTION_TIMEOUT_MS=30000`): po tem času bazen ponovno vzpostavi povezave. 60 s vključuje še zagon Spring Boot aplikacije. 0 izgubljenih zapisov izhaja iz namena outboxa kot trajne vrste. |

### 5.4 Varnost

| ID | Veljavnost | Izvedljivost | Izvor mejne vrednosti |
| --- | --- | --- | --- |
| M13 | **Da.** Meri, ali do podatkov in funkcij dostopajo le pooblaščeni, kar je definicija zaupnosti. Ker je seznam endpointov pridobljen samodejno, novi endpointi ne morejo izpasti. Vključen je horizontalni dostop (organizator A ↔ B), ker je to glavno tveganje zaradi `authenticated()` pravil v `SecurityConfig`. | **Da.** `SecurityConfigTest` in `DatabasePolicyIntegrationTest` že obstajata in sta osnova. Testni JWT je mogoče podpisati s testno skrivnostjo. Glavni strošek je ročna matrika pričakovanih pravic. | OWASP Top 10 2021 A01 (Broken Access Control) je najpogostejša kategorija ranljivosti. Vsako odstopanje je ranljivost, zato je meja 100 %. |
| M14 | **Da.** Preverja, ali se zaupni podatki ne razkrijejo nepooblaščenim, kar je druga plat zaupnosti poleg nadzora dostopa. Seznam polj izhaja iz README, ki ta polja izrecno označi kot interna. | **Da.** Javni endpointi ne zahtevajo prijave. Skripta je preprosta. | README in pregled stanja določata, da javni DTO-ji teh polj ne vračajo. Vsako razkritje je kršitev zahteve, zato je meja 0. |
| M15 | **Da.** Meri, ali sistem preprečuje nepooblaščeno ali neveljavno spremembo podatkov, kar je definicija celovitosti. Preverjanje stanja baze po zahtevi je nujno, ker lahko zahteva vrne napako in vseeno delno spremeni podatke. | **Da.** Integracijski testi na PostgreSQL tečejo v CI. ZAP je brezplačen in se lahko zažene v Dockerju proti `localhost`. | OWASP ASVS 4.0 raven 1 (preverjanje vhodov, nadzor dostopa). Ker je napaka v celovitosti turnirskih podatkov enaka posledici kot pri M2, je meja 100 %. |
| M16 | **Da.** Meri, ali je mogoče dejanje pripisati akterju, kar je definicija odgovornosti. Seznam dejanj so tista, ki lahko povzročijo spor med ekipami. | **Da.** Admin audit endpoint in UI (`/admin/audit`) obstajata. | Pri turnirjih so spori glede rezultatov pogosti, zato mora biti vsako kritično dejanje sledljivo. 90 % dopušča le manjkajoča opisna polja, ne manjkajočih zapisov. |
| M17 | **Da.** Meri, ali sistem sprejme le pristne identitete, kar je definicija avtentičnosti. Primeri pokrivajo znane napade na JWT (`alg=none`, zamenjava algoritma, potekel žeton) in pravilo, da se vloga bere iz baze. | **Da.** Testni razredi za verifier in filter že obstajajo. Gre za razširitev s parametriziranimi primeri. | Znane napake implementacij JWT (RFC 8725, *JWT Best Current Practices*). Vsak sprejet neveljaven žeton je obvod prijave, zato je meja 100 %. |
| M18 | **Da, z omejitvijo.** Ranljive odvisnosti in odsotnost omejevanja zahtev neposredno zmanjšujejo odpornost na napade. Metrika ne meri ranljivosti v lastni kodi, zato jo dopolnjujeta M13 in M15. | **Da.** `npm audit` je vgrajen. Dependency-Check se doda kot Maven vtičnik brez spremembe kode. `RequestRateLimiter` je uporabljen v `MatchImportService` in `SteamAuthService`. | CVSS v3 lestvica: ≥ 7,0 je High, ≥ 9,0 je Critical. Pravilo »0 Critical, High z utemeljitvijo« je običajna praksa pri presoji ranljivosti, ker vsaka ranljivost ni dosegljiva v aplikaciji. |

### 5.5 Ugotovljene grožnje veljavnosti in ukrepi

| Grožnja | Prizadete metrike | Ukrep |
| --- | --- | --- |
| Testno okolje se razlikuje od produkcije (lokalni backend in Supabase v oblaku) | M5, M7, M8, M9 | V poročilu se zapišejo stroj, omrežje, velikost bazena in regija baze. Primerjajo se le meritve v istem okolju. |
| Orakelj za M2/M3 pripravi ista ekipa, ki je napisala kodo | M2, M3 | Pričakovane izide pripravi član, ki ni implementiral `TournamentBracketService` in analitike. Primere preveri drug član. |
| Osnovni seznam funkcij ni formalna specifikacija | M1 | Seznam se zamrzne in priloži poročilu pred merjenjem. |
| Omejitve zunanjih API-jev (OpenDota) | M3 | Uvoz tekem se razporedi, izvaja se brez vzporednosti. |
| Brezplačni paketi gostovanja vplivajo na rezultat | M6, M10 | Rezultat se poroča takšen, kot je. Vpliv paketa se navede kot ugotovitev, ne kot izjema. |

## 6. Načrt izvedbe meritev (za naslednjo nalogo)

| Korak | Metrike | Okolje | Orodja | Ocena časa |
| --- | --- | --- | --- | --- |
| 1. Zamrznitev seznama funkcij in priprava oraklja | M1, M2, M3 | dokumentacija | preglednica | 5 h |
| 2. Varnostni samodejni testi | M13–M17 | CI (PostgreSQL) in lokalno | JUnit, MockMvc, ZAP | 8 h |
| 3. Odvisnosti in omejevanje zahtev | M18 | lokalno | npm audit, Dependency-Check | 1 h |
| 4. Funkcionalni testi in register | M2, M4 | CI in lokalno | Playwright, JUnit | 3 h |
| 5. Obremenitev in viri | M5, M7, M8 | lokalni backend + Supabase | Locust, k6, monitor-backend.ps1 | 3 h |
| 6. Frontend zmogljivost | M6 | Vercel | Lighthouse CLI | 1 h |
| 7. Vbrizgavanje napak in okrevanje | M9, M11, M12 | lokalno + Docker PostgreSQL | WireMock/mock strežnik, Toxiproxy | 6 h |
| 8. Nadzor razpoložljivosti | M10 | produkcija | UptimeRobot / GitHub Actions | 14 dni (vzporedno) |

Rezultati se zapišejo v tabelo z izmerjeno vrednostjo, razredom (C/S/N) in dokazilom. Iz nje se po pravilih iz poglavja 4.1 izračuna ocena podkarakteristik, karakteristik in skupna odločitev o pripravljenosti.
