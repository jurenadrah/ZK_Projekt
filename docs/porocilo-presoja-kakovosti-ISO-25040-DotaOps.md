# Naloga 8 – Izvedba presoje in poročilo (ISO/IEC 25040)

Merjeno 16. 12. 2026 na commitu `2f9513d` (main) in na bazi Supabase, obnovljeni iz varnostne kopije z 2. 12. 2026. Specifikacija je v [nalogi 7](presoja-kakovosti-ISO-25040-DotaOps.md), dokazila pa v [`reports/presoja-kakovosti/`](reports/presoja-kakovosti/).

| Značilnost | Metrika | Izmerjeno | Prag | Ocena |
|---|---|---|---|---|
| Funkcionalna ustreznost | M1 izvedljivi primeri uporabe | 20 / 23 = 87,0 % | ≥ 90 % | ne izpolnjuje |
| Varnost | M2 tabele v `public` z RLS | 24 / 56 = 42,9 % | 100 % | ne izpolnjuje |
| Vzdrževalnost | M3 metode s CC ≤ 10 | 1240 / 1253 = 99,0 % | ≥ 95 % | izpolnjuje |

**M1.** Trije primeri uporabe niso izvedljivi: javni profil ekipe, javni profil igralca in pošiljanje obvestil. Ponudnika za Discord in e-pošto sta prazna, in-app obvestila pa nimajo vmesnika. Ostalih 20 primerov ima celotno pot od strani do backenda ([sledljivost](reports/presoja-kakovosti/m1-primeri-uporabe.md)).

**M2.** Vse tabele aplikacije imajo RLS, nima ga 32 tabel MantisBT. Vloga `anon` ima na teh tabelah pravice za branje, vstavljanje, posodabljanje in brisanje. Z javnim ključem iz brskalnika jih lahko torej bere in spreminja kdorkoli ([dokazilo](reports/presoja-kakovosti/m2-rls.txt)). Branje smo potrdili na `mantis_user_table`. Pisanja nismo preizkusili, da ne bi spreminjali podatkov.

**M3.** Metode so preproste: CC 10 jih presega le 13 od 1.253, CC 50 pa nobena. Najzahtevnejše so v `TournamentService`.

**Odstopanje:** CK 0.7.0 ne prebere Java zapisov (`record`), zato M3 ne vključuje 192 datotek. To so večinoma DTO-ji, vejitve vsebuje 35 od njih. Rezultat velja za 137 tipov. Pragov po merjenju nismo spreminjali.

**Priporočila:**

1. Vklopiti RLS na tabelah `mantis_*` ali jih premakniti v shemo, ki je API ne izpostavlja. Lastnik tabel je `postgres`, s katerim se povezuje tudi MantisBT, zato ga RLS ne bo oviral.
2. Dodati javni strani ekipe in igralca. Backend endpointa `GET /api/teams/**` in `GET /api/profiles/**` sta že javna. Povezati je treba tudi in-app obvestila.
3. Razdeliti `TournamentService` in `TeamRosterService`. M3 sicer dosega prag, vendar [naloga 9](gqm-vzdrzevalnost-DotaOps.md) pokaže, da se kompleksnost in odvisnosti zbirajo v teh dveh servisih.
