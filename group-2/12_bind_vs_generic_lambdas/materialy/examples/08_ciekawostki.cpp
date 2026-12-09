// Cel: ciekawostki - cechy typów, rozmiar, konwersja do wskaźnika, liczba placeholderów.
#include <functional>
#include <iostream>
#include <type_traits>

int add(int a, int b) {
    return a + b;
}

int main() {
    using namespace std::placeholders;
    std::cout << std::boolalpha;

    auto b = std::bind(add, _1, 10);
    auto l = [](int x) { return add(x, 10); };

    std::cout << "1) Biblioteka umie rozpoznac bind i placeholdery:\n";
    std::cout << "  is_bind_expression<bind>:   " << std::is_bind_expression_v<decltype(b)> << '\n';
    std::cout << "  is_bind_expression<lambda>: " << std::is_bind_expression_v<decltype(l)> << '\n';
    std::cout << "  is_placeholder<_1>: " << std::is_placeholder_v<std::remove_cv_t<decltype(_1)>> << '\n';
    std::cout << "  is_placeholder<_7>: " << std::is_placeholder_v<std::remove_cv_t<decltype(_7)>> << '\n';

    std::cout << "2) Lambda bez przechwycen nic nie przechowuje, bind musi trzymac wskaznik:\n";
    std::cout << "  lambda pusta? " << std::is_empty_v<decltype(l)> << '\n';
    std::cout << "  bind pusty?   " << std::is_empty_v<decltype(b)> << '\n';

    std::cout << "3) Lambda bez przechwycen -> zwykly wskaznik na funkcje (bind tego nie umie):\n";
    int (*fn_ptr)(int) = l;
    auto plus_one = +[](int x) { return x + 1; }; // unarny + wymusza konwersję
    std::cout << "  fn_ptr(5) = " << fn_ptr(5) << ", plus_one(5) = " << plus_one(5) << '\n';
    std::cout << "  typ plus_one to wskaznik? " << std::is_pointer_v<decltype(plus_one)> << '\n';

    std::cout << "4) Lambdy moga byc constexpr (C++17) - wynik liczony przy kompilacji:\n";
    constexpr auto cube = [](auto x) { return x * x * x; };
    static_assert(cube(3) == 27);
    std::cout << "  cube(3) = " << cube(3) << " (sprawdzone static_assert)\n";

    std::cout << "5) Kazda lambda ma WLASNY, unikalny typ:\n";
    auto a1 = [] { return 1; };
    auto a2 = [] { return 1; };
    std::cout << "  ten sam typ? " << std::is_same_v<decltype(a1), decltype(a2)> << '\n';
    std::cout << "  ale wyniki: " << a1() << " i " << a2() << '\n';
}
