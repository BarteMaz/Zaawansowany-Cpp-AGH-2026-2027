// Cel: generyczne lambdy - auto, auto&&..., przeciążenia, lambdy szablonowe (C++20).
#include <functional>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

// Dwie przeciążone funkcje o tej samej nazwie
void show(int x) {
    std::cout << "  int: " << x << '\n';
}
void show(const std::string& s) {
    std::cout << "  string: " << s << '\n';
}

int main() {
    using namespace std::placeholders;

    std::cout << "1) Jedna lambda, wiele typow:\n";
    auto double_val = [](const auto& x) { return x + x; };
    std::cout << "  " << double_val(21) << ' ' << double_val(1.25) << ' ' << double_val(std::string{"miau"}) << '\n';

    std::cout << "2) Przeciazona funkcja:\n";
    // auto bad = std::bind(show, _1);   // BLAD: ktore 'show'? kompilator nie wie
    auto only_int = std::bind(static_cast<void (*)(int)>(show), _1); // dziala, ale tylko dla int
    only_int(7);
    auto both = [](const auto& x) { show(x); }; // wybór przeciążenia przy KAŻDYM wywołaniu
    both(7);
    both(std::string{"Maxwell"});

    std::cout << "3) Perfect forwarding - lambda 'przezroczysta':\n";
    auto forward_call = [](auto&&... args) -> decltype(auto) {
        return show(std::forward<decltype(args)>(args)...);
    };
    forward_call(42);
    forward_call(std::string{"forward"});

    std::cout << "4) Lambda szablonowa (C++20) - nazwany typ T:\n";
    auto sum = []<typename T>(const std::vector<T>& v) {
        T result{};
        for (const T& x : v) {
            result += x;
        }
        return result;
    };
    std::cout << "  " << sum(std::vector<int>{1, 2, 3}) << ' '
              << sum(std::vector<std::string>{"bo", "in", "g"}) << '\n';

    std::cout << "5) Wynik bind tez przyjmie rozne typy, jesli funkcja jest generyczna:\n";
    auto with_bang = std::bind([](const auto& x, char c) { std::cout << "  " << x << c << '\n'; }, _1, '!');
    with_bang(123);
    with_bang("tekst");

    std::cout << "6) Wlasny bind_front w 4 linijkach (generyczna lambda zwraca lambde):\n";
    auto my_bind_front = [](auto f, auto... bound) {
        return [=](auto&&... rest) {
            return std::invoke(f, bound..., std::forward<decltype(rest)>(rest)...);
        };
    };
    auto add3 = [](int a, int b, int c) { return a + b + c; };
    auto plus_110 = my_bind_front(add3, 100, 10);
    std::cout << "  plus_110(5) = " << plus_110(5) << '\n';
}
