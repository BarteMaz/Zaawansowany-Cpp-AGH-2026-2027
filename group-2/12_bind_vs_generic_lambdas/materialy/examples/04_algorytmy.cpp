// Cel: bind i lambdy w algorytmach STL - prawdziwe zadanie: ranking graczy.
#include <algorithm>
#include <functional>
#include <iostream>
#include <string>
#include <vector>

struct Player {
    std::string nick;
    int points;
};

void print_players(const std::vector<Player>& players) {
    for (const auto& p : players) {
        std::cout << "  " << p.nick << ": " << p.points << '\n';
    }
}

int main() {
    using namespace std::placeholders;

    std::vector<Player> players{{"Maxwell", 420}, {"Mruczek", 1337}, {"Nyan", 69}, {"Boing", 777}};

    // --- 1. Ile graczy ma ponad 500 punktów? ---
    // bind: porównaj (pole points z _1) > 500  -> zagnieżdżony bind
    const auto count_bind = std::count_if(players.begin(), players.end(),
                                          std::bind(std::greater<>{}, std::bind(&Player::points, _1), 500));
    // lambda: czytasz jak zdanie po polsku
    const auto count_lambda = std::count_if(players.begin(), players.end(),
                                            [](const Player& p) { return p.points > 500; });
    std::cout << "Ponad 500 pkt: bind=" << count_bind << ", lambda=" << count_lambda << '\n';

    // --- 2. Sortowanie malejąco po punktach ---
    std::sort(players.begin(), players.end(),
              std::bind(std::greater<>{}, std::bind(&Player::points, _1), std::bind(&Player::points, _2)));
    std::cout << "Ranking (bind):\n";
    print_players(players);

    // To samo lambdą - tym razem rosnąco po nicku, generyczne parametry
    std::sort(players.begin(), players.end(), [](const auto& a, const auto& b) { return a.nick < b.nick; });
    std::cout << "Alfabetycznie (generyczna lambda):\n";
    print_players(players);

    // C++20 ranges: projekcja zamiast bind - najkrócej
    std::ranges::sort(players, std::greater<>{}, &Player::points);
    std::cout << "Ranking (ranges + projekcja):\n";
    print_players(players);

    // --- 3. Bonus +100 dla wszystkich ---
    std::vector<int> points;
    for (const auto& p : players) {
        points.push_back(p.points);
    }
    std::transform(points.begin(), points.end(), points.begin(), std::bind(std::plus<>{}, _1, 100));
    std::transform(points.begin(), points.end(), points.begin(), [bonus = 100](int p) { return p + bonus; });
    std::cout << "Po dwoch bonusach:";
    for (int p : points) {
        std::cout << ' ' << p;
    }
    std::cout << '\n';

    // --- 4. Pierwszy gracz z nickiem na literę 'N' ---
    const char letter = 'N';
    const auto it = std::find_if(players.begin(), players.end(),
                                 [letter](const Player& p) { return !p.nick.empty() && p.nick.front() == letter; });
    if (it != players.end()) {
        std::cout << "Pierwszy na '" << letter << "': " << it->nick << '\n';
    }
}
