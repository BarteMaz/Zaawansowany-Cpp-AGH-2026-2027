# Projekty studentów

W ramach przedmiotu studenci realizują projekty (godziny projektowe kończą się projektem). Ta strona zbiera odnośniki
do nich, żeby można było zobaczyć, co zrobili inni, i żeby kolejne roczniki miały inspirację.

Repozytorium **nie przechowuje kodu projektów**. Zbieramy tylko nazwę, link do Waszego repozytorium, użyte biblioteki
(z linkami) i krótki opis. Kod zostaje u Was i podlega licencji, którą sami wybierzecie.

Dodanie wpisu jest dobrowolne i nie wpływa na zaliczenie projektu.

## Lista projektów

<!-- LISTA:START -->
_Brak wpisów._
<!-- LISTA:END -->

Lista jest generowana skryptem `tools/projects_index.py` z plików `projekty/grupa-N/*.md`.
Nie edytujcie jej ręcznie. Po włączeniu pull requesta odświeża ją prowadzący.

## Jak dodać swój projekt

1. Zrób fork repozytorium (jeśli jeszcze go nie masz) i utwórz branch, np. `projekt/grupa-1/moj-program`.
2. Skopiuj `projekty/szablon_wpisu.md` do `projekty/grupa-<N>/<nazwa-projektu>.md`.
   W nazwie pliku używaj małych liter, cyfr i myślników (bez polskich znaków i spacji).
3. Uzupełnij pola wpisu (opis poniżej) i usuń wszystkie `TODO`.
4. Opcjonalnie sprawdź wpis lokalnie (wymaga Pythona 3, bez dodatkowych pakietów):
   ```bash
   python3 tools/projects_index.py --check
   ```
   Te same sprawdzenia uruchamiają się automatycznie w pull requeście.
5. Otwórz pull request do gałęzi `master` z tytułem `[projekt][grupa-N] <nazwa projektu>`.
   Do projektów służy **osobny szablon opisu** (inny niż do materiałów na laboratoria). Nie wybiera się go
   z listy, tylko wchodzi na adres z parametrem `template=projekt.md`:
   ```
   https://github.com/baziorek/Zaawansowany-Cpp-AGH-2026-2027/compare/master...<twoj-login>:<twoj-branch>?quick_pull=1&template=projekt.md
   ```
   Jeśli szablon się nie załadował, skopiuj treść z pliku `.github/PULL_REQUEST_TEMPLATE/projekt.md`.
6. Zmiany we wpisie (np. nowy adres repozytorium) zgłaszaj kolejnym pull requestem. Usunięcie wpisu
   także następuje na prośbę autora.

Wpis można też utworzyć bez klonowania: na swoim forku użyj w GitHubie przycisku *Add file → Create new file*
i wpisz ścieżkę `projekty/grupa-<N>/<nazwa-projektu>.md`.

## Pola wpisu

| Pole | Wymagane | Co wpisać |
|------|:--------:|-----------|
| `nazwa` | tak | Nazwa projektu. |
| `repozytorium` | tak | Pełny adres (`https://...`) publicznie dostępnego repozytorium. Linkowanie prywatnego repozytorium nie ma sensu. |
| `autorzy` | tak | Login GitHub, pseudonim lub imię i nazwisko, według uznania. |
| `opis` | tak | 1–3 zdania (20–400 znaków): czym jest program i do czego służy. Tak jak pierwsze zdanie dobrego README, bez reklamy. |
| `biblioteki` | tak | Jedna biblioteka w linii w formacie `Nazwa \| https://adres \| do czego użyta` (komentarz opcjonalny). Wpisz wszystkie istotne, także bibliotekę do testów i użyte części Boost. |
| `zagadnienia` | nie | Zagadnienia zaawansowanego C++ z zajęć użyte w projekcie, po przecinku. |

Przykład (fikcyjny):

```
---
nazwa: Szachownica
repozytorium: https://github.com/jan-kowalski/szachownica
autorzy: jan-kowalski
opis: Aplikacja okienkowa do analizy partii szachowych zapisanych w formacie PGN. Wczytuje partię, pokazuje kolejne pozycje na planszy i ocenia je prostym silnikiem.
biblioteki:
  - Qt 6 | https://www.qt.io | interfejs graficzny
  - Boost.Asio | https://www.boost.org/doc/libs/release/doc/html/boost_asio.html | komunikacja z silnikiem
  - Catch2 | https://github.com/catchorg/Catch2 | testy jednostkowe
zagadnienia: concepts, ranges, std::expected
---
```

## README projektu

Zgodnie z kryteriami zaliczenia projektu, repozytorium projektu powinno zawierać `README.md`, z którego wynika:
czym jest program, jak go uruchomić i jakie ma zależności. Używanie AI nie jest zakazane, ale należy to uczciwie
opisać (jakie narzędzie i do czego). Warto, żeby ta sama informacja była dostępna w samej aplikacji
(pomoc w interfejsie lub `-h`/`--help`).
