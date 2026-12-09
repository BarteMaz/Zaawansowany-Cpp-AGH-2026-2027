// Cel: callbacki (system zdarzeń) - bind i lambdy razem w std::function.
#include <functional>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

class Button {
public:
    explicit Button(std::string name) : name_(std::move(name)) {}

    // Przyjmujemy COKOLWIEK, co da się wywołać jako void(int)
    void on_click(std::function<void(int)> handler) {
        handlers_.push_back(std::move(handler));
    }

    void click(int click_num) const {
        std::cout << "[" << name_ << "] klik #" << click_num << '\n';
        for (const auto& h : handlers_) {
            h(click_num);
        }
    }

private:
    std::string name_;
    std::vector<std::function<void(int)>> handlers_;
};

void log_event(const std::string& level, int click_num) {
    std::cout << "  " << level << ": przycisk wcisniety " << click_num << " raz\n";
}

struct Counter {
    int total = 0;
    void add(int delta) {
        total += delta;
    }
};

int main() {
    using namespace std::placeholders;

    Button f5{"F5"};
    Counter counter;

    // 1. Wolna funkcja z dodatkowym argumentem - bind
    f5.on_click(std::bind(log_event, "INFO", _1));

    // 2. To samo lambdą
    f5.on_click([](int n) { log_event("DEBUG", n); });

    // 3. Metoda obiektu - bind_front (C++20). Obiekt przez wskaźnik: brak kopii!
    f5.on_click(std::bind_front(&Counter::add, &counter));

    // 4. Lambda z init-capture (C++14): własny stan wewnątrz handlera
    f5.on_click([cat = std::string{"Maxwell"}, own_count = 0](int) mutable {
        ++own_count;
        std::cout << "  " << cat << " slyszy klik po raz " << own_count << "\n";
    });

    // 5. Generyczna lambda też pasuje do std::function<void(int)>
    f5.on_click([](auto n) {
        if (n % 2 == 0) {
            std::cout << "  parzysty klik!\n";
        }
    });

    f5.click(1);
    f5.click(2);
    std::cout << "Suma w liczniku: " << counter.total << '\n';
}
