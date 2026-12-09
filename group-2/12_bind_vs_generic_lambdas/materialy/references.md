# Źródła i dalsza lektura

## Dokumentacja

- [cppreference: std::bind](https://en.cppreference.com/cpp/utility/functional/bind)
- [cppreference: std::bind_front, std::bind_back](https://en.cppreference.com/cpp/utility/functional/bind_front)
- [cppreference: std::placeholders](https://en.cppreference.com/cpp/utility/functional/placeholders)
- [cppreference: std::is_bind_expression](https://en.cppreference.com/cpp/utility/functional/is_bind_expression)
- [cppreference: wyrażenia lambda](https://en.cppreference.com/cpp/language/lambda)
- [cppreference: std::mem_fn](https://en.cppreference.com/cpp/utility/functional/mem_fn)
- [cppreference: std::move_only_function](https://en.cppreference.com/cpp/utility/functional/move_only_function)

## Artykuły

- [Abseil Tip of the Week #108: Avoid std::bind](https://abseil.io/tips/108) — dlaczego Google zakazuje binda
- [C++ Stories: 5 Advantages of C++ Lambda Expressions](https://www.cppstories.com/2020/05/lambdasadvantages.html/)
- [clang-tidy: modernize-avoid-bind](https://clang.llvm.org/extra/clang-tidy/checks/modernize/avoid-bind.html)
- Scott Meyers, *Effective Modern C++* (O'Reilly 2014), Item 32 (init capture) i Item 34 (Prefer lambdas to std::bind)

## Propozycje do standardu

- [N3649](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2013/n3649.html): generyczne lambdy (C++14)
- [N3648](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2013/n3648.html): init-capture (C++14)
- [P0356R5](https://wg21.link/p0356r5): `std::bind_front` (C++20)
- [P2387R3](https://wg21.link/p2387r3): `std::bind_back` (C++23)
- [P0847R7](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2021/p0847r7.html): deducing this (C++23)
