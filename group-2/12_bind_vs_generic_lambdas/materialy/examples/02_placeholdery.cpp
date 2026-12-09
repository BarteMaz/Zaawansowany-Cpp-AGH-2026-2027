// Cel: jak działają placeholdery _1, _2 ... i jak to samo zapisać lambdą.
#include <functional>
#include <iostream>
#include <string>

void introduce(const std::string& name, int age, const std::string& city) {
    std::cout << "  " << name << " (" << age << " lat) z miasta " << city << '\n';
}

int subtract(int a, int b) {
    return a - b;
}

int main() {
    using namespace std::placeholders;

    std::cout << "1) Wszystkie argumenty zwiazane z gory:\n";
    auto now = std::bind(introduce, "Maxwell", 7, "Krakow");
    now();
    auto now_l = [] { introduce("Maxwell", 7, "Krakow"); };
    now_l();

    std::cout << "2) Miasto zwiazane, reszta wolna:\n";
    auto from_krakow = std::bind(introduce, _1, _2, "Krakow");
    from_krakow("Damian", 21);
    auto from_krakow_l = [](const std::string& name, int age) { introduce(name, age, "Krakow"); };
    from_krakow_l("Damian", 21);

    std::cout << "3) Zamiana kolejnosci argumentow (_2, _1):\n";
    auto reversed = std::bind(subtract, _2, _1);
    std::cout << "  bind:   reversed(10, 3) = " << reversed(10, 3) << '\n';
    auto reversed_l = [](int a, int b) { return subtract(b, a); };
    std::cout << "  lambda: reversed(10, 3) = " << reversed_l(10, 3) << '\n';

    std::cout << "4) Ten sam placeholder dwa razy:\n";
    auto square = std::bind(std::multiplies<>{}, _1, _1);
    std::cout << "  bind:   square(5) = " << square(5) << '\n';
    auto square_l = [](auto x) { return x * x; };
    std::cout << "  lambda: square(5) = " << square_l(5) << '\n';

    std::cout << "5) Nadmiarowe argumenty sa po cichu IGNOROWANE przez bind:\n";
    auto always_99 = std::bind(subtract, 100, 1);
    std::cout << "  always_99(1, 2, 3) = " << always_99(1, 2, 3) << '\n';
    // Lambda robi to tylko wtedy, gdy wyraźnie o to poprosisz:
    auto always_99_l = [](auto&&...) { return subtract(100, 1); };
    std::cout << "  lambda(1, 2, 3)    = " << always_99_l(1, 2, 3) << '\n';
}
