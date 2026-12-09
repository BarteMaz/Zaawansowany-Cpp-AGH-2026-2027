### Uwaga dla użytkowników repozytorium 'Zaawansowany-Cpp-AGH-2026-2027'
Materiały w tym katalogu są zrobione w formie statycznej strony internetowej hostowanej pod adresem https://kfestofil.com/StdBind/. W przypadku gdybym w przyszłości postanowił przestać hostować strone, w tym katalogu umieszczony jest jej kod źródłowy z public/StdBind (poza ZIP-em do pobrania paczki, bez sensu zajmować miejsce ^^). Plik index.html powinien uruchamiać się w dowolnej przeglądarce i serwować (prawie) pełną funkcjonalność oryginalnej strony.

Poniżej oryginalna treść README.md

# std::bind vs generyczne lambdy

Materiały do nauki C++ (C++11 → C++23): porównanie `std::bind`, `std::bind_front` / `std::bind_back` oraz lambd (w tym generycznych i z `init-capture`).

## Zawartość paczki

| Plik | O czym | Poziom |
|---|---|---|
| `examples/01_po_co.cpp` | jeden problem, cztery rozwiązania | 1 |
| `examples/02_placeholdery.cpp` | `_1`, `_2`, zamiana kolejności, ignorowanie argumentów | 2 |
| `examples/03_metody.cpp` | metody i pola klas, `bind_front`, `std::ref`, `mem_fn` | 2 |
| `examples/04_algorytmy.cpp` | ranking graczy: `sort`, `count_if`, `transform`, ranges | 2 |
| `examples/05_callbacki.cpp` | przycisk i handlery w `std::function` | 2 |
| `examples/06_generyczne.cpp` | `auto`, przeciążenia, forwarding, lambdy szablonowe | 2 |
| `examples/07_pulapki.cpp` | cztery pułapki `std::bind` | 3 |
| `examples/08_ciekawostki.cpp` | cechy typów, rozmiar, wskaźniki, `constexpr` | 3 |
| `examples/09_cpp23.cpp` | `bind_back`, `this auto`, `move_only_function` | 3 |
| `expected/*.txt` | oczekiwane wyjścia wszystkich przykładów | — |
| `check.sh` / `check.ps1` | kompiluje wszystko i porównuje wyniki z `expected/` | — |
| `SCIAGA.md` | szybka ściąga składniowa | — |
| `references.md` | dokumentacja, artykuły i propozycje do standardu | — |

## Wymagania i kompilacja

Działa z GCC 11+, Clang 14+ oraz MSVC 2022 (`/std:c++20`). Przykład `09_cpp23.cpp` wymaga `-std=c++23` (na starszym kompilatorze też się skompiluje, ale wypisze informację, których funkcji C++23 brakuje).

Pojedynczy przykład:

```bash
g++ -std=c++20 -Wall -Wextra -Wpedantic examples/01_po_co.cpp -o po_co
./po_co
```

Wszystkie przykłady naraz (Linux / macOS / Git Bash):

```bash
bash check.sh
```

Windows PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File check.ps1
```
