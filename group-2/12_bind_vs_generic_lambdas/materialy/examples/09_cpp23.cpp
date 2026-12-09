// Cel: nowości z C++23 - bind_back, rekurencyjne lambdy (deducing this), move_only_function.
// Kompiluj z -std=c++23. Każda część ma zabezpieczenie #if, więc starszy kompilator
// też skompiluje plik - wypisze wtedy tylko informację, czego brakuje.
#include <functional>
#include <iostream>
#include <memory>
#include <string>
#include <utility>

std::string decorate(const std::string& text, const std::string& left, const std::string& right) {
    return left + text + right;
}

int main() {
    std::cout << "1) std::bind_back - przyklej argumenty od KONCA:\n";
#if defined(__cpp_lib_bind_back) && __cpp_lib_bind_back >= 202202L
    auto in_stars = std::bind_back(decorate, "*~ ", " ~*");
    std::cout << "  " << in_stars("Maxwell") << '\n';
#else
    std::cout << "  (brak std::bind_back w tej bibliotece)\n";
#endif
    auto in_stars_l = [](const std::string& t) { return decorate(t, "*~ ", " ~*"); };
    std::cout << "  " << in_stars_l("lambda") << '\n';

    std::cout << "2) Rekurencyjna lambda bez std::function (deducing this):\n";
#if defined(__cpp_explicit_this_parameter) && __cpp_explicit_this_parameter >= 202110L
    auto factorial = [](this auto const& self, int n) -> long long { return n <= 1 ? 1 : n * self(n - 1); };
    std::cout << "  factorial(10) = " << factorial(10) << '\n';
#else
    std::cout << "  (kompilator nie obsluguje 'this auto')\n";
#endif

    std::cout << "3) std::move_only_function - wreszcie lambda z unique_ptr w 'function':\n";
#if defined(__cpp_lib_move_only_function) && __cpp_lib_move_only_function >= 202110L
    auto treasure = std::make_unique<int>(42);
    std::move_only_function<int()> open = [p = std::move(treasure)] { return *p; };
    std::cout << "  open() = " << open() << '\n';
#else
    std::cout << "  (brak std::move_only_function w tej bibliotece)\n";
#endif
}
