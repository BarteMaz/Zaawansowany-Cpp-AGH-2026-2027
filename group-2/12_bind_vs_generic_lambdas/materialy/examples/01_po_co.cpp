// Cel: ten sam problem rozwiązany czterema sposobami.
// Algorytm chce funkcji JEDNOargumentowej, a my mamy DWUargumentową.
#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>

bool greater_than(int x, int threshold) {
    return x > threshold;
}

// Sposób z epoki kamienia łupanego (C++98): ręczny obiekt funkcyjny
struct GreaterThan {
    int threshold;
    bool operator()(int x) const {
        return x > threshold;
    }
};

int main() {
    using namespace std::placeholders; // _1, _2, ...

    const std::vector<int> scores{3, 15, 7, 42, 10, 11};
    const auto b = scores.begin();
    const auto e = scores.end();

    // 1. Ręczny funktor - działa, ale trzeba pisać całą klasę
    const auto a1 = std::count_if(b, e, GreaterThan{10});

    // 2. std::bind (C++11) - "przyklej" 10 jako drugi argument, _1 zostaw wolne
    const auto a2 = std::count_if(b, e, std::bind(greater_than, _1, 10));

    // 3. Zwykła lambda (C++11)
    const auto a3 = std::count_if(b, e, [](int x) { return greater_than(x, 10); });

    // 4. Generyczna lambda (C++14) - parametr typu auto
    const auto a4 = std::count_if(b, e, [](auto x) { return greater_than(x, 10); });

    std::cout << "funktor:            " << a1 << '\n';
    std::cout << "std::bind:          " << a2 << '\n';
    std::cout << "lambda:             " << a3 << '\n';
    std::cout << "generyczna lambda:  " << a4 << '\n';
}
