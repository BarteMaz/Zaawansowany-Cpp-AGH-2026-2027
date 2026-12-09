# Ściąga: std::bind vs lambda

| Chcę… | `std::bind` / `bind_front` | lambda |
|---|---|---|
| przykleić 2. argument | `bind(f, _1, 10)` | `[](auto x){ return f(x, 10); }` |
| przykleić 1. argument | `bind_front(f, 10)` | `[](auto x){ return f(10, x); }` |
| zamienić kolejność | `bind(f, _2, _1)` | `[](auto a, auto b){ return f(b, a); }` |
| wywołać metodę na konkretnym obiekcie | `bind_front(&T::m, &obj)` | `[&obj](auto x){ return obj.m(x); }` |
| wyciągnąć pole obiektu | `bind(&T::field, _1)` / `mem_fn(&T::field)` | `[](const T& obj){ return obj.field; }` |
| referencję zamiast kopii | `std::ref(x)`, `std::cref(x)` | `[&x]` |
| przenieść obiekt | `bind(f, std::move(p))` | `[p = std::move(p)]` |
| obsłużyć przeciążenia | `static_cast<R(*)(A)>(f)` | `[](const auto& x){ return f(x); }` |
| przekazać wszystko dalej | — | `[](auto&&... a){ return f(std::forward<decltype(a)>(a)...); }` |

## Zasady

- **Domyślnie: lambda.** Gdy chcesz tylko ustawić pierwszy argument funkcji albo obiekt (`this`) dla metody: `std::bind_front`. `std::bind`: tylko czytaj i przepisuj.
- **Pułapki `std::bind`:** argumenty liczone **raz** (w momencie wywołania `bind`), domyślnie **kopiuje**, **ignoruje** nadmiarowe argumenty przy wywołaniu, **wywołuje** zagnieżdżone bindy, nie lubi przeciążeń.
- **Pułapki lambdy:** uważaj na `[&]`, gdy lambda przeżyje zmienne, do których ma referencje (callback zapisany na później = wisząca referencja).
