
# Turinys {#turinys .unnumbered}

1.  [Įvadas]{.underline}

2.  Pagrindinė dalis [/ Analizė]{.underline}

    1.  [OOP pagrindas]{.underline}

    2.  [Projektavimo modelis - Singleton]{.underline}

    3.  [Kompozicija ir agregacija]{.underline}

    4.  [Failų skaitymas ir]{.underline} rašymas

    5.  Testavimas

3.  [Rezultatai ir]{.underline} santrauka

4.  [Išvados]{.underline}

# Įvadas

> **„Kartuvės"** - tai lietuvių kalba sukurta žodžių atspėjimo žaidimas
> „Hangman", sukurtas naudojant „Pygame" biblioteką. Žaidėjas pasirenka
> temą (maistas, gyvūnai arba šalys), tada spėja paslėptą žodį po vieną
> raidę arba įvedant visą žodį. Žaidimas suteikia 6 bandymus, kol
> personažas yra „pakartas". Taškų sistema skiria daugiau taškų už
> mažiau klaidų, o rezultatai yra išsaugomi tarp sesijų.

## Kaip paleisti programą {#kaip-paleisti-programą .unnumbered}

> **Reikalavimai:** Python 3.13+, [uv
> (https://docs.astral.sh/uv/]{.underline}) paketų tvarkyklė.

## Kaip naudotis programa {#kaip-naudotis-programa .unnumbered}

1.  *M***eniu ekranas** - spustelėkite vieną iš trijų temų mygtukų:
    *Maistas*, *Gyvūnai* arba *Šalys*.

2.  **Žaidimo ekranas** - įveskite vieną raidę arba visą žodį ir
    paspauskite **Enter**, kad spėtumėte. Teisinga raidė žodyje yra
    atskleidžiama.![](./image3.png){width="5.138998250218723e-2in"
    height="5.138779527559055e-2in"} Neteisinga raidė įtraukiama į
    „neteisingų raidžių" sąrašą, o žaidimas tęsiasi.

3.  **Rezultatų ekranas** - rodo „Laimėjai!" arba "Pralaimėjai\...",
    atskleistą žodį ir surinktus taškus. Spauskite **„Žaisti dar
    kartą"**, kad žaistumėte dar kartą, arba **„Išeiti",** kad
    išeitumėte.

# 2 Analizė {#analizė .unnumbered}

## 2.1 OOP pagrindas {#oop-pagrindas .unnumbered}

### Inkapsuliacija {#inkapsuliacija .unnumbered}

Inkapsuliacija - tai objektinio programavimo principas, kai duomenys ir
su jais dirbantys metodai sujungiami klasėje, o vidinis veikimo
mechanizmas paslepiamas nuo išorės.

Klasėje „Player" vidinė būsena (**guessed_letters**, **tried_words**,
**total_score**) valdoma išimtinai per metodus. Joks išorinis kodas
negali neteisingai pakeisti šių duomenų, nes visas priėjimas vyksta per
metodus **guess_letter()** ir **guess_word()**.

> ():

Panašiai ir klasė „GameController" slepia savo būsenų valdymo logiką už
privačių metodų (**\_start_game**, **\_go_to_result**, **\_go_to_menu**)
bei privataus kintamojo **\_state**. Metodas **run()** yra vienintelė
vieša sąsaja, skirta valdyti programos vykdymą.

### Abstrakcija {#abstrakcija .unnumbered}

Abstrakcija reiškia, kad vartotojui pateikiama tik esminė sąsaja, o
įgyvendinimo detalės yra paslėptos.

„BaseView" yra abstrakti bazinė klasė, paveldinti iš Python **abc.ABC**,
kuri apibrėžia sąsają, kurią turi įgyvendinti visi vaizdai, tačiau
nenurodo, kaip tai turi būti atlikta.

> GameController veikia tik su BaseView sąsaja - jam nereikia žinoti, ar
> jis piešia meniu, žaidimą ar rezultatų ekraną.

### Paveldėjimas {#paveldėjimas .unnumbered}

Paveldėjimas leidžia klasei perimti tėvinės klasės savybes ir metodus,
juos pakartotinai naudoti bei prireikus išplėsti ar pakeisti jos
elgseną.

> Visos trys vaizdo klasės paveldimos iš BaseView:

Paveldėdama iš **BaseView**, kiekviena vaizdo klasė privalo įgyvendinti
metodus **draw()** ir **handle_event()**. Jei bandoma sukurti klasės
objektą, kurioje bent vienas iš šių metodų nėra įgyvendintas, vykdymo
metu sukeliama **TypeError** klaida.

### Polimorfizmas {#polimorfizmas .unnumbered}

Polimorfizmas reiškia, kad tas pats metodo iškvietimas gali veikti
skirtingai, priklausomai nuo konkretaus objekto tipo.

Klasė **GameController** šiuo metu aktyvų vaizdą saugo kintamajame
**\_active_view**, kurio tipas yra **BaseView**, ir besąlygiškai kviečia
metodą **draw()**. Dėl polimorfizmo kiekvienas konkretus vaizdas į šį
kvietimą reaguoja savaip, todėl nupiešiamas teisingas ekranas, nors
valdikliui nereikia žinoti konkretaus objekto tipo.

> Kai \_active_view yra perpriskiriamas GameView arba ResultView, ta
> pati eilutė self.\_active_view.draw()
>
> automatiškai iššaukia reikiamą įgyvendinimą.

## Dizaino modelis - Singleton

> **Naudotas modelis:** Singleton
>
> **Kas tai yra:** Singleton modelis užtikrina, kad klasė turės tik
> vieną egzempliorių per visą programos veikimo laiką, ir suteikia
> prieigą prie jo iš bet kurios vietos.
>
> Kodėl jis tinka šiai programai: „Pygame" langas gali būti sukurtas tik
> vienas. Sukūrus kelis „Screen" ar lango valdymo objektus, gali
> atsirasti konfliktų, nes jie bandytų valdyti tą pačią grafinę
> išvestį.\
> Singleton modelis užtikrina, kad toks objektas būtų vienintelis, taip
> apribojant jo kūrimą programos lygmeniu.
>
> Kaip jis įgyvendintas:

####  {#section-2 .unnumbered}

**\_\_new\_\_ metodas Python kalboje yra iškviečiamas prieš \_\_init\_\_
ir yra atsakingas už paties objekto sukūrimą. Jei \_instance jau
egzistuoja, jis iš karto grąžinamas, o \_\_init\_\_ vykdymas
kontroliuojamas papildomu \_initialized kintamuoju, kad objektas nebūtų
inicializuojamas pakartotinai.**

Dėl šio mechanizmo visi Screen() kvietimai grąžina tą patį objektą,
todėl išraiška Screen() is Screen() visada yra True.

####  {#section-3 .unnumbered}

#### Palyginimas su alternatyvomis: {#palyginimas-su-alternatyvomis .unnumbered}

> ![](./image4.png){width="4.0976596675415575e-2in"
> height="4.0971128608923886e-2in"} **„Factory Method"** gali kurti
> vaizdo objektus (meniu, žaidimo ekranus), tačiau neužkerta kelio langų
> dubliavimui.
>
> ![](./image4.png){width="4.0976596675415575e-2in"
> height="4.0971128608923886e-2in"} **Singleton** yra tinkamiausias
> modelis šiuo atveju, nes apribojimas susijęs su *instancijų
> skaičiumi*, o ne su objektų kūrimo logika.

## Kompozicija ir agregacija

Kompozicija (stipri nuosavybė - vaikas negali egzistuoti be tėvo):

Kompozicija reiškia, kad vienas objektas yra kito objekto dalis ir jo
gyvavimo ciklas priklauso nuo „tėvinio" objekto.

Žaidimo kontekste Game valdo Player objektą. Nors Player gali būti
sukuriamas išorėje ir perduodamas į Game, žaidimo logika yra glaudžiai
susieta su žaidėjo būsena. Metodas Game.submit_letter() tiesiogiai
keičia player.guessed_letters, taip atnaujindamas žaidėjo būseną žaidimo
eigoje.

**Agregacija (silpna nuosavybė -- dalys gali egzistuoti
nepriklausomai):**

Agregacija reiškia ryšį, kai vienas objektas „surenka" kitus objektus,
tačiau jų gyvavimo ciklai nėra priklausomi.

Šioje programoje GameController turi nuorodas į WordManager, Player ir
įvairius vaizdo objektus. Šie objektai gali būti sukurti ir egzistuoti
nepriklausomai nuo GameController, taip pat gali būti pakartotinai
naudojami kitose programos dalyse. GameController tik koordinuoja jų
veikimą, bet nėra atsakingas už jų gyvavimo ciklą.

„WordManager" skaito žodžių sąrašą nepriklausomai nuo konkrečios žaidimo
sesijos. Taip pat „Player" kaupia taškus per kelis raundus, todėl jo
būsena išlieka tarp **\_start_game()** metodo iškvietimų.

## Failų skaitymas ir rašymas

> Programa naudoja JSON failus nuolatinėms duomenims saugoti.
>
> **Skaitymas - data/words.json** (įkeliama vieną kartą paleidžiant
> programą):
>
> **Skaitymas ir rašymas - data/scores.json** (atnaujinama po kiekvienų
> užbaigtų žaidimų):
>
> Failas sukuriama automatiškai po pirmojo užbaigto žaidimo.
> ensure_ascii=False užtikrina, kad lietuviškios raidės(ą, č, ę, ė, š ir
> kt.) būtų išsaugotos teisingai.

## Testavimas

> Vienetiniai testai apima visą modelio sluoksnį (29 testai). Testai
> parašyti naudojant unittest sistemą ir gali būti paleidžiami naudojant
> pytest arba python -m unittest:
>
> Testai suskirstyti į tris „TestCase" klases:
>
> **Klasė Failas Testai**
>
> TestWordManager tests/test_word_manager.py 3
>
> TestPlayer testai/test_player.py 9
>
> TestGame testai/test_game.py 17
>
> Pavyzdys iš TestGame, iliustruojantis TDD taškų skaičiavimo formulės
> aprėptį:

# Rezultatai ir santrauka

-   Žaidimas visiškai įgyvendina numatytus funkcinius reikalavimus:
    raidžių ir žodžių spėjimą, 6 gyvybių sistemą, ASCII „Kartuvių",
    kuris progresuoja su kiekviena klaida, ir „Žaisti dar kartą" eigą.

-   MVC atskyrimas buvo sėkmingai išlaikytas - modelio klasės (Game,
    Player, WordManager) neapima jokių Pygame importų ir gali būti
    testuojamos be ekrano, kaip patvirtina 29 sėkmingai išlaikyti
    vienetiniai testai.

-   Pagrindinis iššūkis buvo nuosekliai tvarkyti lietuviškus Unicode
    raides (ą, č, ė, š, ž ir kt.): visi palyginimai atliekami po
    normalizavimo į mažąsias raides, o visose failų įvedimo ir išvedimo
    operacijose naudojamas kodavimas

-   „encoding=\"utf-8\"" su parametru „ensure_ascii=False". Taškų
    skaičiavimo formulė (6 − klaidos) × 10 + 40 duoda vertes nuo 40 iki
    100 už pergalę ir 0 už pralaimėjimą, o tai buvo patikrinta atliekant
    specialius vienetinius testus kiekvienam ribiniam atvejui.

# Išvados

#### Ką pavyko pasiekti šiuo darbu? {#ką-pavyko-pasiekti-šiuo-darbu .unnumbered}

####  {#section-4 .unnumbered}

> Puikiai veikiantis, gerai struktūrizuotas Kartuvių žaidimas lietuvių
> kalba, kuris praktiniame kontekste demonstruoja visus keturis OOP
> pagrindus: inkapsuliaciją „Player" ir „Game" modeliuose; abstrakciją
> per „BaseView ABC"; paveldėjimą trijose konkrečiose vaizdo klasėse; ir
> polimorfizmą viename „self.\_active_view.draw()" iškvietime, kuris
> valdo visą atvaizdavimo ciklą. „Screen" naudojamas „Singleton" modelis
> garantuoja vieną „Pygame" langą per visą programos veikimo laiką.

#### Koks yra rezultatas? {#koks-yra-rezultatas .unnumbered}

> Python programa su 12 šaltinio failų, 29 išlaikytais vienetiniais
> testais, JSON pagrįstu rezultatų išsaugojimu ir švaria MVC
> architektūra, kuri visiškai atskiria žaidimo logiką nuo atvaizdavimo.

#### Ateities perspektyvos: {#ateities-perspektyvos .unnumbered}

> ![](./image5.png){width="4.1666666666666664e-2in"
> height="4.166010498687664e-2in"} **Naujos temos** - pridėti naują
> masyvą į data/words.json: nereikia keisti kodo.
>
> ![](./image5.png){width="4.027777777777778e-2in"
> height="4.027777777777778e-2in"} **AI žaidėjas** - sukurti
> AIPlayer(Player), kuris perrašo guess_letter() su dažnio pagrįsta
> raidžių pasirinkimo strategija: Game klasė priima bet kokį Player
> egzempliorių.
>
> ![](./image5.png){width="4.1666666666666664e-2in"
> height="4.166010498687664e-2in"} **Sudėtingumo lygiai** - sukurkite
> „Game" pakaitinę klasę (pvz., „HardGame") su mažesniu leidžiamų klaidų
> skaičiumi arba laikmačiu.
>
> ![](./image5.png){width="4.1666666666666664e-2in"
> height="4.166010498687664e-2in"} **Kelių žaidėjų režimas** - ėjimais
> pagrįsta struktūra jau palaiko žaidėjų ėjimų kaitaliojimą: išplėsti
>
> „GameController" klasę, kad ji galėtų saugoti „Player" objektų sąrašą.
