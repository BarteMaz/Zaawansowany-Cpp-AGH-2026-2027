// Cel: wiązanie metod i pól klasy - bind, lambda, bind_front (C++20), mem_fn.
#include <algorithm>
#include <functional>
#include <iostream>
#include <iterator>
#include <string>
#include <vector>

struct Cat {
    std::string name;
    int hunger = 0;

    void feed(int portions) {
        hunger -= portions;
        std::cout << "  " << name << " zjada " << portions << ", glod: " << hunger << '\n';
    }
};

int main() {
    using namespace std::placeholders;

    Cat maxwell{"Maxwell", 10};

    std::cout << "Metoda + wskaznik na obiekt:\n";
    // Pierwszy argument po metodzie to OBIEKT (tu: wskaźnik), na którym ją wołamy
    auto feed_bind = std::bind(&Cat::feed, &maxwell, _1);
    feed_bind(3);

    auto feed_lambda = [&maxwell](int portions) { maxwell.feed(portions); };
    feed_lambda(2);

    // C++20: bind_front - bez placeholderów, "przyklej z przodu i tyle"
    auto feed_front = std::bind_front(&Cat::feed, &maxwell);
    feed_front(1);

    std::cout << "Pulapka: bind KOPIUJE obiekt podany przez wartosc:\n";
    auto feed_copy = std::bind(&Cat::feed, maxwell, _1); // kopia z hunger == 4
    feed_copy(100);                                      // karmimy klona...
    std::cout << "  prawdziwy " << maxwell.name << " ma glod: " << maxwell.hunger << '\n';

    std::cout << "Naprawa: std::ref:\n";
    auto feed_ref = std::bind(&Cat::feed, std::ref(maxwell), _1);
    feed_ref(4);

    std::cout << "Wskaznik na POLE klasy:\n";
    const std::vector<Cat> cats{{"Maxwell", 0}, {"Mruczek", 3}, {"Nyan", 9}};
    std::vector<std::string> names;
    std::transform(cats.begin(), cats.end(), std::back_inserter(names), std::bind(&Cat::name, _1));
    std::transform(cats.begin(), cats.end(), std::back_inserter(names),
                   [](const Cat& c) { return c.name; });
    std::transform(cats.begin(), cats.end(), std::back_inserter(names), std::mem_fn(&Cat::name));
    for (const auto& name : names) {
        std::cout << name << ' ';
    }
    std::cout << '\n';
}
