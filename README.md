# Podstawy zaawansowanego C++ — AGH 2026/2027

Materiały przygotowywane przez studentów w ramach zajęć **Podstawy zaawansowanego C++** na Wydziale Elektrotechniki,
Automatyki, Informatyki i Inżynierii Biomedycznej AGH, kierunek **Informatyka i Systemy Inteligentne**
(rok akademicki 2026/2027). Jest to przedmiot kontynuacyjny nauki C++ po semestrze języka C++ (kurs podstawowy) oraz po semestrze języka C.

## Cel przedmiotu

Przedmiot ma za zadanie stworzyć okazje pod bycie seniorem programowania z C++, czyli:
- nie dostajemy materiałów na tacy, sami szukamy informacji, czyli każdy uczestnik musi:
   - przygotować materiały z danego zagadnienia
   - przygotować zadania z innego zagadnienia
   - przygotować quiz ABCD z innego zagadnienia
- mamy zostać specjalistami ("seniorami") w danej dziedzinie (w tym wypadku dla określonych zagadnień) i pomóc "juniorom" w wykonaniu zadań tak aby zrozumieli co robią
- C++ się dynamicznie rozwija, nowe standardy rozszerzają sam język C++ a także bibliotekę standardową - nie wystarczy się nauczyć C++, trzeba jeszcze **nauczyć się uczyć** na własną rękę i nadążać aby nie zostać "dinozaurem"


## Jak przygotować i oddać materiały

Każda grupa przygotowuje **jeden komplet materiałów** do zajęć laboratoryjnych i quizu sprawdzającego
obecność/motywację do lektury. Materiały trafiają do repozytorium **wyłącznie przez pull requesty**.

### Struktura katalogów

```
grupa-<N>/<nr-materiału>_<nazwa-materialu-po-angielsku>
```

Przykład dla roku akademickiego 2026/2027, grupa 1:

```
grupa-1/1_modules
```

- `<nazwa-materialu-po-angielsku>` – należy to wziąć z tabelki poniżej:


## Program zajęć — sekcje i materiały

| Lp. | Sekcja | Tematy | Grupa | Materiały |
|----:|--------|--------|------:|-----------|
| 1 | Moduły i organizacja kodu | Moduły C++, zarządzanie zależnościami, `import` | 1 | _brak — oczekuje na PR_ |
| 2 | Czas i literały | `std::chrono`, własne literały znakowe | 1 | _brak — oczekuje na PR_ |
| 3 | Szablony — podstawy zaawansowane | Variadic templates, fold expressions | 2 | _brak — oczekuje na PR_ |
| 4 | Metaprogramowanie | `type_traits`, SFINAE, `if constexpr`, perfect forwarding | 2 | _brak — oczekuje na PR_ |
| 5 | Concepts i ranges | Concepts, `std::ranges`, algorytmy i widoki | 3 | _brak — oczekuje na PR_ |
| 6 | Warianty i obsługa błędów | `std::variant`, `std::expected`, wyjątki | 3 | _brak — oczekuje na PR_ |
| 7 | Programowanie funkcyjne | Lambda (generyczne), funktory, `std::bind`, algorytmy funkcyjne | 4 | _brak — oczekuje na PR_ |
| 8 | Pamięć i operatory | Inteligentne wskaźniki, wyjątki własne, operator porównania | 4 | _brak — oczekuje na PR_ |
| 9 | Testy jednostkowe | Frameworki testowe, GoogleTest, pisanie testów | 4 | _brak — oczekuje na PR_ |

### Zasady pull requestów

1. Utwórz **osobny branch** dla swojego materiału, np. `grupa-1/moduly`.
2. Dodaj **jeden plik `.md`** do katalogu swojej grupy (jeden temat = jeden plik).
3. Zawartość pliku: tytuł, krótki opis tematu, kluczowe pojęcia, przykłady kodu, linki do dokumentacji
   (cppreference, Boost) i/lub literatury z sylabusa.
4. Otwórz pull request do `main`. Tytuł PR: `[grupa-N] <nazwa tematu>`.
5. Po akceptacji PR-u **zaktualizuj tabelę poniżej** (lub poproś prowadzącego) — link do pliku pojawi się
   w tabeli sekcji.
Można jako submodule, chociaż proszę nie usuwać

### Licencja
TODO:

## Dlaczego warto wrzucić

Studenci, którzy to wrzucili są altruistami - z własnej woli dzielą się swoją pracą.




________________
# Podstawy zaawansowanego C++ — AGH 2026/2027

Repozytorium zawiera materiały przygotowywane przez studentów w ramach przedmiotu **Podstawy zaawansowanego C++**
na Wydziale Elektrotechniki, Automatyki, Informatyki i Inżynierii Biomedycznej AGH
(kierunek Informatyka i Systemy Inteligentne, rok akademicki 2026/2027).
Przedmiot kontynuuje naukę C++ po semestrze języka C oraz po podstawowym kursie C++.

Sylabus: <https://sylabusy.agh.edu.pl/pl/document/ef798e14-2263-488e-a429-71429f8e2d72.pdf>

## Cel przedmiotu

Przedmiot ma stworzyć warunki, w których uczestnik może dojść do poziomu „seniora" w wybranym obszarze C++.
W praktyce oznacza to, że:

- materiałów nie dostajemy w gotowej formie, tylko szukamy ich samodzielnie;
- zespół przygotowujący dane zagadnienie opracowuje materiały do nauki, zadania na zajęcia oraz quiz ABCD;
- na zajęciach ten zespół pomaga pozostałym („juniorom") rozwiązywać zadania, tak aby rozumieli to, co robią,
  a nie tylko uzyskali działający kod;
- C++ rozwija się szybko (nowe standardy zmieniają zarówno język, jak i bibliotekę standardową),
  więc samo opanowanie obecnej wersji języka nie wystarcza. Potrzebna jest umiejętność samodzielnego uczenia się.

## Po co to repozytorium

Aby wszyscy uczestnicy zajęć mieli dostęp do materiałów swoich kolegów w przyszłości, gdy będą ich potrzebować.
Wiele z omawianych zagadnień nie jest w tak dobrze opracowanych w internecie w pojedynczych artykułach, stąd takie opracowania mają wartość. Ponadto materiały generowane przez AI są słabe do nauki - zbyt szczegółowe, dlatego materiały po wielu iteracjach są w znacznie bardziej przystępnej formie.
Zachęcamy do korzystania z nich także poza AGH.

## Jak dodać swoje materiały

Materiały trafiają do repozytorium **wyłącznie przez pull requesty**. Nie mamy uprawnień do zapisu w tym
repozytorium, więc pracujemy na własnej kopii (forku).

1. Zrób fork repozytorium i sklonuj go lokalnie.
2. Utwórz osobny branch o nazwie zgodnej z katalogiem, np. `grupa-1/01_modules`.
3. Dodaj katalog zgodnie ze strukturą opisaną poniżej.
4. Otwórz pull request do gałęzi `master` tego repozytorium. Tytuł PR: `[grupa-N] NN_nazwa_angielska`,
   np. `[grupa-1] 01_modules`.
5. W opisie pull requesta uzupełnij szablon, w tym **oświadczenie autorów** (patrz niżej).
   Pull request bez zaznaczonego oświadczenia nie zostanie włączony do repozytorium.
6. Poprawki wprowadzaj kolejnymi commitami na tym samym branchu; pull request zaktualizuje się automatycznie.
7. Nie musisz podawać prawdziwego imienia i nazwiska dla GITa.
8. Jeśli autor materiałów nie znosi Microsoftu przez co nie chce korzystać z ich usług (w tym Githuba) to może to zrobić kolega/koleżanka (pod warunkiem otrzymania wszystkich zgód).

Tabelę z programem zajęć (poniżej) aktualizuje prowadzący po włączeniu pull requesta.
Prosimy, aby nie modyfikować jej we własnych pull requestach, ponieważ prowadzi to do konfliktów.

### Struktura katalogów

```
grupa-<N>/<NN>_<nazwa_angielska>/
├── materialy/ lub materialy.md    materiały do nauki
├── zadania/ lub zadania.md        zadania na zajęcia
└── quiz.*                         quiz ABCD w formacie np. Markdown, ale też może być jeden z formatów Moodle np.: GIFT
```

`<N>` to numer grupy, `<NN>` to dwucyfrowy numer zagadnienia, a nazwę angielską
należy wziąć z tabeli w sekcji „Program zajęć". Zależnie od przygotowanej formy wrzucamy plik lub katalog z plikami (np. jak materiały to jeden plik to wrzucamy jako jeden plik)
Przykład dla grupy 1:

```
grupa-1/01_modules/
```

### Wymagania dotyczące zawartości

- **Materiały** prowadzą od podstaw (po co to jest, gdzie się przydaje, jakie problemy rozwiązuje),
  przez przykłady użycia (od najprostszych do praktycznych), po ciekawostki dla zainteresowanych.
  Powinny być zrozumiałe dla osoby, która nie zna tematu.
- **Zadania** da się wykonać bez pomocy AI, wyłącznie na podstawie przygotowanych materiałów.
  Przykłady i zadania powinny działać także na starszych kompilatorach, dlatego jako bazowy standard
  przyjmujemy C++20. Jeśli coś wymaga nowszego standardu, należy to wyraźnie zaznaczyć.
- **Quiz** ma format GIFT, zgodny z przygotowanymi materiałami. Pytania powinny wymagać znajomości materiału,
  tzn. nie mogą dawać się rozstrzygnąć samym zdrowym rozsądkiem.
- Cały kod (identyfikatory, napisy, nazwy plików) piszemy po angielsku. Komentarze mogą być po polsku.
- Każdy przykład kodu powinien zostać skompilowany i uruchomiony przed wysłaniem pull requesta.
  W opisie PR podaj kompilator, jego wersję i użyty standard.
- Źródła (dokumentacja, [cppreference](https://en.cppreference.com), dokumentacja Boost, artykuły, literatura
  z sylabusa) podajemy w formie linków lub odnośników bibliograficznych.
  Fragmenty cudzych tekstów można cytować wyłącznie w zakresie dozwolonym prawem, z podaniem źródła.
- W zadaniach nie wrzucamy szkodliwych prompt injection (dozwolone jest zasugerowanie śmiesznych nazw zmiennych ale nie róbmy szkód typu usuwanie plików)

Błędy w materiałach (np. niekompilujące się przykłady) obniżają ocenę zespołu. Mają też znaczenie praktyczne,
bo wprowadzają w błąd pozostałych uczestników zajęć i kolejne roczniki.

## Oświadczenie autorów i licencja

Aby materiały mogły być bezpiecznie używane i rozwijane, każdy pull request musi zawierać oświadczenie autorów
(szablon pojawia się automatycznie w opisie PR). Jego treść:

1. Jesteśmy autorami przesyłanych materiałów. Z cudzych utworów korzystamy wyłącznie w sposób zgodny z prawem
   (cytat, link, utwór udostępniony na licencji pozwalającej na dalsze rozpowszechnianie) i wskazujemy źródła.
2. Materiały nie naruszają praw autorskich osób trzecich. W szczególności nie przekazujemy treści
   pochodzących z płatnych kursów, szkoleń ani innych źródeł o ograniczonym dostępie bez zgody ich właściciela.
3. Wyrażamy zgodę na nieodpłatne wykorzystywanie materiałów na potrzeby dowolnych zajęć:
   przez koleżanki i kolegów z grupy, roku i uczelni oraz przez inne osoby w Polsce i poza nią.
4. Wyrażamy zgodę na modyfikowanie i rozwijanie materiałów w przyszłości przez inne osoby, w tym prowadzącego.
   Historia zmian jest przechowywana przez system kontroli wersji.
5. Materiały udostępniamy na licencji [Creative Commons Uznanie autorstwa — Na tych samych warunkach 4.0
   (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.pl).

Autorstwo można wskazać loginem GitHub w nagłówku pliku `README.md` danego zagadnienia. Można też się podpisać z imienia i nazwiska (jak ktoś chce).
Jest to opcjonalne, ale historia commitów i tak zachowa informację o autorach.

## Program zajęć

Nazwy katalogów w kolumnie „Katalog" należy stosować dokładnie w podanej postaci.
Oznaczenia [I] i [II] pochodzą z sylabusa.

| Lp. | Zagadnienie | Katalog | Blok | Materiały |
|----:|-------------|---------|:----:|-----------|
| 1 | Moduły w C++ | `01_modules` | I | _brak, oczekuje na PR_ |
| 2 | Czas w C++: `std::chrono` | `02_chrono` | I | _brak, oczekuje na PR_ |
| 3 | Literały znakowe | `03_character_literals` | I | _brak, oczekuje na PR_ |
| 4 | Szablony: variadic templates i fold expressions | `04_variadic_templates_and_fold_expressions` | II | _brak, oczekuje na PR_ |
| 5 | Metaprogramowanie | `05_metaprogramming` | II | _brak, oczekuje na PR_ |
| 6 | Perfect forwarding | `06_perfect_forwarding` | I | _brak, oczekuje na PR_ |
| 7 | Cechy typów (`type_traits`) | `07_type_traits` | I | _brak, oczekuje na PR_ |
| 8 | Koncepty | `08_concepts` | II | _brak, oczekuje na PR_ |
| 9 | Zakresy (`ranges`) | `09_ranges` | II | _brak, oczekuje na PR_ |
| 10 | `std::expected` | `10_expected` | I | _brak, oczekuje na PR_ |
| 11 | `std::variant` | `11_variant` | I | _brak, oczekuje na PR_ |
| 12 | `std::bind` vs generyczne lambdy | `12_bind_vs_generic_lambdas` | II | _brak, oczekuje na PR_ |
| 13 | Kontenery i widoki | `13_containers_and_views` | II | _brak, oczekuje na PR_ |
| 14 | Porównywanie | `14_comparison` | I | _brak, oczekuje na PR_ |
| 15 | Biblioteka Boost | `15_boost` | II | _brak, oczekuje na PR_ |
| 16 | Testy jednostkowe | `16_unit_testing` | II | _brak, oczekuje na PR_ |

Zagadnień jest 16, a zajęć laboratoryjnych 14, dlatego część zajęć obejmuje więcej niż jedno zagadnienie.

## Licencja

Treści w tym repozytorium są udostępniane na licencji CC BY-SA 4.0 (pełny tekst w pliku `LICENSE`),
chyba że w danym katalogu zaznaczono inaczej i wynika to z licencji użytych źródeł.