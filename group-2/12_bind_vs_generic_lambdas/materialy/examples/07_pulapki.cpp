// Cel: pułapki std::bind, które lambdy rozwiązują (albo przynajmniej pokazują wprost).
#include <functional>
#include <iostream>
#include <memory>
#include <utility>

int next_number() {
    static int number = 0;
    return ++number;
}

void issue_ticket(int number) {
    std::cout << "  bilet nr " << number << '\n';
}

void increment(int& x) {
    ++x;
}

int double_val(int x) {
    return 2 * x;
}
int add(int a, int b) {
    return a + b;
}
int apply(const std::function<int(int)>& f, int x) {
    return f(x);
}

int main() {
    using namespace std::placeholders;

    std::cout << "PULAPKA 1: argumenty bind sa liczone RAZ, w chwili tworzenia.\n";
    auto ticket_bind = std::bind(issue_ticket, next_number()); // next_number() wywołane TERAZ
    ticket_bind();
    ticket_bind();
    std::cout << " lambda liczy przy kazdym wywolaniu:\n";
    auto ticket_lambda = [] { issue_ticket(next_number()); };
    ticket_lambda();
    ticket_lambda();

    std::cout << "PULAPKA 2: bind kopiuje, nawet gdy funkcja chce referencji.\n";
    int counter = 0;
    auto inc_copy = std::bind(increment, counter); // w środku siedzi KOPIA counter
    inc_copy();
    inc_copy();
    std::cout << "  po bind z kopia:    counter = " << counter << '\n';
    auto inc_ref = std::bind(increment, std::ref(counter));
    inc_ref();
    inc_ref();
    std::cout << "  po bind z std::ref: counter = " << counter << '\n';
    auto inc_lambda = [&counter] { increment(counter); }; // & widać od razu w kodzie
    inc_lambda();
    std::cout << "  po lambdzie [&]:    counter = " << counter << '\n';

    std::cout << "PULAPKA 3: bind w bind jest WYWOLYWANY, a nie przekazywany.\n";
    auto composed = std::bind(add, std::bind(double_val, _1), _1); // x -> 2x + x
    std::cout << "  composed(5) = " << composed(5) << '\n';
    // std::bind(apply, std::bind(double_val, _1), _1) da się utworzyć, ale jego WYWOŁANIE
    // się nie skompiluje: wewnętrzny bind zostałby wywołany i apply dostałby int zamiast funkcji.
    std::function<int(int)> wrapped = std::bind(double_val, _1); // std::function to już nie "bind expression"
    auto apply_double = std::bind(apply, wrapped, _1);
    std::cout << "  apply_double(5) = " << apply_double(5) << '\n';
    auto apply_lambda = [](int x) { return apply(double_val, x); };
    std::cout << "  lambda:           " << apply_lambda(5) << '\n';

    std::cout << "PULAPKA 4: obiekty tylko-do-przeniesienia (unique_ptr).\n";
    auto treasure = std::make_unique<int>(42);
    auto open = [p = std::move(treasure)] { return *p; }; // init-capture, C++14
    std::cout << "  lambda z unique_ptr: " << open() << '\n';
    auto treasure2 = std::make_unique<int>(7);
    auto open_bind = std::bind([](const std::unique_ptr<int>& p) { return *p; }, std::move(treasure2));
    std::cout << "  bind z unique_ptr:   " << open_bind() << '\n';
    // Uwaga: ani 'open', ani 'open_bind' NIE wejdzie do std::function (wymaga kopiowania).
    std::cout << "  treasure po przeniesieniu jest pusty: " << std::boolalpha << (treasure == nullptr) << '\n';
}
