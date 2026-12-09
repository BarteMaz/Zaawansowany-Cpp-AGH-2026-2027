#!/usr/bin/env bash
# Kompiluje wszystkie przykłady z ostrzeżeniami traktowanymi jako błędy
# i porównuje ich wyjście z plikami w expected/.
# Uruchom z dowolnego katalogu: bash /sciezka/do/check.sh
#   CXX=clang++ bash check.sh
set -euo pipefail
cd -- "$(dirname -- "$0")"
compiler="${CXX:-c++}"
build_dir="$(mktemp -d "${TMPDIR:-/tmp}/bind-check.XXXXXX")"
trap 'rm -rf -- "$build_dir"' EXIT
"$compiler" --version | head -n 1
for source in examples/*.cpp; do
    name="$(basename "$source" .cpp)"
    std=c++20
    [ "$name" = 09_cpp23 ] && std=c++23
    "$compiler" -std="$std" -Wall -Wextra -Wpedantic -Werror "$source" -o "$build_dir/$name"
    "$build_dir/$name" | tr -d '\r' > "$build_dir/$name.txt"
    if [ "$name" = 09_cpp23 ]; then
        # Wynik zależy od tego, ile C++23 zna Twój kompilator - tylko pokazujemy
        sed 's/^/    | /' "$build_dir/$name.txt"
    else
        diff -u "expected/$name.txt" "$build_dir/$name.txt"
    fi
    printf 'OK %s (-std=%s)\n' "$name" "$std"
done
echo "Wszystko gra!"
