# Celoten pogovor z agentom UI: presoja kakovosti DotaOps

Ta datoteka ohranja obe uporabniški sporočili in celoten odgovor agenta za
pripravo presoje. Podrobna specifikacija merjenja je v
[načrtu presoje kakovosti](./presoja-kakovosti-ISO-25040-DotaOps.md).

## Sporočilo uporabnika

> Na projektu boste izvedli presojo kakovosti po postopku ISO/IEC 25040. Na podlagi modela ISO/IEC 25010:2023 izberite 3 karakteristike kakovosti, ki so za vaš projekt najpomembnejše, in izbiro utemeljite. Za vsako izbrano podkarakteristiko določite eno merljivo metriko, kriterije odločanja (mejne vrednosti) in način merjenja. Za vsako metriko nato preverite, ali res meri izbrano podkarakteristiko, ali jo je na vašem projektu mogoče izmeriti in na čem temelji mejna vrednost. Meritve za sedaj še ne izvedete.
>
> Potrebe naloge:
> Model kakovosti z utemeljitvijo, specifikacija merjenja (metrike, kriteriji) Pripravite tudi celoten pogovor z agentom UI.

## Ponovljeno sporočilo uporabnika

> Na projektu boste izvedli presojo kakovosti po postopku ISO/IEC 25040. Na podlagi modela ISO/IEC 25010:2023 izberite 3 karakteristike kakovosti, ki so za vaš projekt najpomembnejše, in izbiro utemeljite. Za vsako izbrano podkarakteristiko določite eno merljivo metriko, kriterije odločanja (mejne vrednosti) in način merjenja. Za vsako metriko nato preverite, ali res meri izbrano podkarakteristiko, ali jo je na vašem projektu mogoče izmeriti in na čem temelji mejna vrednost. Meritve za sedaj še ne izvedete.
>
> Potrebe naloge:
> Model kakovosti z utemeljitvijo, specifikacija merjenja (metrike, kriteriji) Pripravite tudi celoten pogovor z agentom UI.


## Odgovor agenta UI

Pripravil sem načrt presoje kakovosti DotaOps po postopku ISO/IEC 25040.
Izbral sem tri karakteristike kakovosti izdelka ISO/IEC 25010:2023 in za
vsako eno podkarakteristiko:

| Karakteristika | Podkarakteristika | Metrika | Kriterij |
| --- | --- | --- | --- |
| Funkcionalna ustreznost | Funkcionalna pravilnost | Delež kritičnih preverjanj turnirskih izidov, ki se ujemajo z vnaprej določeno referenco. | 100 % uspešnih preverjanj. |
| Učinkovitost delovanja | Časovno obnašanje | p95 trajanja javnega kataloga pri 20 sočasnih virtualnih uporabnikih. | p95 < 1.000 ms. |
| Varnost | Integriteta | Delež nepooblaščenih poskusov spremembe, ki so zavrnjeni in ne spremenijo podatkov. | 100 % zavrnjenih poskusov in 0 sprememb stanja. |

Izbiro utemeljujejo kritičnost pravilnih rezultatov za turnirje, obstoječi
ponovljiv k6 profil javnega kataloga ter vloge in zaščitene operacije
aplikacije. Pri vsaki metriki načrt opredeli postopek merjenja, presodi,
ali meri izbrano podkarakteristiko, ali jo je mogoče izmeriti na DotaOps in
na čem temelji prag. Pragovi so projektni kriteriji, ne univerzalne meje,
ki bi jih določal ISO.

Meritev v okviru te naloge nisem izvedel. Dokument določa le načrt in
kriterije za poznejšo izvedbo; vključno s k6 testom, primerjavo turnirskih
rezultatov in negativnimi testi dostopa. Celotna specifikacija, predvidena
testna okolja, omejitve veljavnosti in viri so v
[načrtu presoje](./presoja-kakovosti-ISO-25040-DotaOps.md).

## Nadaljnja vprašanja in odgovori

### Sporočilo uporabnika

> ali je plan da M1 deluje preko preverjanja unit testov?

### Odgovor agenta UI

Ne. M1 je načrtovan kot black-box preverjanje javnega prikaza prek UI/API-ja
in primerjava turnirskih rezultatov z vnaprej določenimi referenčnimi
podatki. Unit testi bi lahko dodatno preverili poslovno logiko, ne bi pa sami
potrdili, da uporabniku prikazani rezultati in napredovanje ustrezajo referenci.

### Sporočilo uporabnika

> razloži mi kako se bo merila M1 metrika

### Odgovor agenta UI

Pred testom se določi seznam kritičnih pričakovanj in referenčne vrednosti.
Vsak vnaprej zapisan pogoj je eno preverjanje. Metrika je:
`100 × uspešna preverjanja / vsa načrtovana preverjanja`. Če bi bilo na primer
8 od 8 preverjanj pravilnih, bi bil rezultat 100 %; 7 od 8 bi pomenilo 87,5 %
in FAIL. Kriterij je 100 %, ker lahko napačen rezultat spremeni potek turnirja.
Če testni podatki ali okolje manjkajo, se označi BLOCKED, ne PASS. Meritev
takrat še ni bila izvedena.

### Sporočilo uporabnika

> določi seznam kritičnih pričakovanj za javni turnir in bracket, skupaj z referenčnimi vrednostmi iz znanega testnega nabora.

### Odgovor agenta UI

Za demo turnir `DotaOps Demo Cup` (`dotaops-demo-cup`) je bil pripravljen
kontrolni seznam osmih preverjanj: javni prikaz turnirja, javni bracket,
udeleženci in izid prvega polfinala, udeleženci in izid drugega polfinala ter
udeleženci in stanje finala. Referenčne vrednosti iz znanega nabora so:

- `R1-M1`: Radiant Wolves premaga Roshan Hunters z 2:0; napreduje Radiant Wolves.
- `R1-M2`: Ancient Titans premaga Dire Ravens z 2:1; napreduje Ancient Titans.
- `R2-M1`: Radiant Wolves proti Ancient Titans, BO5, Scheduled, 0:0.

Predvideni prag je bil 8/8. Kasneje je bil seznam popravljen: javna
dostopnost in obstoj tekem sta predpogoja, ne točkovani preverjanji M1, zato
je končni imenovalec 6. Podrobnosti so v [načrtu presoje](./presoja-kakovosti-ISO-25040-DotaOps.md).

### Sporočilo uporabnika

> zakaj je omenjen demo scenariju FT-03

### Odgovor agenta UI

FT-03 je obstoječi funkcionalni scenarij »Javni pregled bracketa in
napredovanja« v [funkcionalni dokumentaciji](./funkcionalni-pregled-in-testni-scenariji.md).
Omenjen je kot vir pričakovanih ekip, rezultatov polfinalov in stanja finala.
FT-03 je vir za M1 kontrolni seznam, ne meritev in ne unit test.

### Sporočilo uporabnika

> napiši te primere V namenski integracijski bazi z ločenimi testnimi računi izvesti seznam negativnih primerov,

### Odgovor agenta UI

Za M3 je bilo predlaganih pet negativnih primerov: anonimen poskus oddaje
rezultata tekme (pričakovano 401); PLAYER brez organizatorskih pravic poskuša
spremeniti rezultat (403); organizator A posega v tekmo turnirja B (403);
ne-kapetan ekipe A spreminja vlogo soigralca (403); kapetan ekipe A spreminja
vlogo člana ekipe B (403). V vsakem primeru se pred in po zahtevku primerja
stanje tekme, bracketa ali rosterja. Nobena poslovna sprememba ni dovoljena.

### Sporočilo uporabnika

> iz kje si ustvaril te poiskuse, ali so iz testnih scenarijev

### Odgovor agenta UI

Primeri niso prepisani iz FT-03. Oblikovani so za načrt M3 na podlagi API
poti in pravil dostopa v `MatchManagementController`,
`MatchManagementService`, `TeamRosterController` in `TeamRosterService`.
Obstoječi testi pokrivajo sorodne tokove, ne pa nujno vseh pet predlaganih
primerov.

### Sporočilo uporabnika

> zapiši to še v M3: M3 primere sem oblikoval za načrt presoje na podlagi API poti in pravil dostopa v `MatchManagementController`, `MatchManagementService`, `TeamRosterController` in `TeamRosterService`.

### Odgovor agenta UI

Opomba o izvoru primerov je dodana v razdelek M3 načrta presoje. Dodano je
tudi pojasnilo, da niso prepis FT-03, ki preverja javni bracket.

### Sporočilo uporabnika

> ali so to vsi primeri ki jih bomo merili

### Odgovor agenta UI

Da. Pet primerov v tabeli je celoten obseg trenutne M3 metrike; kriterij je
5/5 zavrnjenih poskusov brez sprememb. To ni izčrpen varnostni pregled vseh
endpointov ali kombinacij vlog.

### Sporočilo uporabnika

> zapiši celoten seznam primerov ki bodo za M3 zagotavljali varnost → integriteta

### Odgovor agenta UI

Seznam petih primerov je bil dopolnjen z začetnim stanjem testnih zapisov,
ločenimi računi, zahtevami, pričakovanimi statusi in podatki, ki morajo
ostati nespremenjeni. Predvideni so: anonimen zapis tekme; PLAYER zapis
turnirja, ki ga ne upravlja; organizator A zapis tekme organizatorja B;
član ekipe poskuša spremeniti vlogo soigralca; kapetan ekipe A poskuša
spremeniti vlogo člana ekipe B. Meritev ni bila izvedena.

### Sporočilo uporabnika

> Pri M1 ali je 8 dovolj preverjanj da zadostimo Povezava z modelom:funkcionalna ustreznost → funkcionalna pravilnost.

### Odgovor agenta UI

Število 8 ni prag iz standarda. Osem preverjanj zadošča le za omejeno
trditev o pravilnosti javnega prikaza bracketa DotaOps Demo Cup v FT-03, ne
pa za funkcionalno pravilnost celotnega izdelka. Za strožjo povezavo sta
javni dostop in obstoj bracketa predpogoja, v metriki pa se štejejo samo
primerjave pričakovanih podatkov in izidov. Zato je bil imenovalec M1
spremenjen na šest.

### Sporočilo uporabnika

> kako bomo v naslenjem koraku izvajali meritve po teh specifikacijah

### Odgovor agenta UI

Meritve se izvedejo v namenskem testnem okolju, ne v produkciji:

1. Zabeležiti commit/verzijo aplikacije, pripraviti testno bazo, potrditi demo
   podatke ter ustvariti testne račune za M3.
2. Za M1 potrditi javni dostop in obstoj treh tekem kot predpogoja; nato
   primerjati šest referenčnih podatkov za `R1-M1`, `R1-M2` in `R2-M1`.
   Kriterij je 6/6 PASS.
3. Za M2 zagnati k6 profil in izpisati p95 stopnje `stress-20-vu`;
   kriterij je manj kot 1.000 ms.
4. Za M3 izvesti pet API zahtev z ločenimi računi, preveriti pričakovane
   statuse 401/403 in primerjati stanje baze pred/po. Kriterij je 5/5
   zavrnjenih poskusov in nič sprememb.
5. Zabeležiti rezultate, okolje, dokazila in odločitev PASS/FAIL/BLOCKED.

Meritve niso bile izvedene.

### Sporočilo uporabnika

> to pomeni da bomo pri M1 in M3 poklikali na spletni strani aplikacije sami

### Odgovor agenta UI

Ne čisto. M1 je predviden kot ročni pregled javne strani in bracketa, pri
katerem se šest vrednosti primerja s pričakovanji. M3 ni zgolj klikanje po
UI-ju: zahteve se pošljejo neposredno na API, preverijo se 401/403 in z
neodvisnim branjem testne baze potrdi, da podatki niso bili spremenjeni. M2
se meri s k6.

### Sporočilo uporabnika

> posodobi datoteko s pogovorom z UI agentom

### Odgovor agenta UI

Ta datirani prepis sem dopolnil z nadaljnjimi vprašanji in odgovori o M1,
M2, M3, viru testnih primerov ter načinu izvedbe meritev.

