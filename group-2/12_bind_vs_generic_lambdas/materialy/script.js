// ASCII Nyan Cat w tytule karty (jak na stronie głównej)
const sideFrames = [
  "~-_-~-_-=[,, ..]:3 std::bind",
  "-_-~-_-~=[.. ,,]:3 std::bind",
  "_-~-_-~-=[,, ..]:3 vs lambda",
  "-~-_-~-_=[.. ,,]:3 vs lambda",
  "~-_-~-_-=[,, ..];3 std::bind",
  "-_-~-_-~=[.. ,,];3 std::bind",
  "_-~-_-~-=[,, ..];3 vs lambda",
  "-~-_-~-_=[.. ,,];3 vs lambda"
];
const CALM_TITLE = "std::bind vs generyczne lambdy";
let frame = 0;
setInterval(() => {
  if (document.body.classList.contains("calm")) return;
  document.title = sideFrames[frame % sideFrames.length];
  frame++;
}, 180);

// ---------- Kolorowanie składni C++ (tylko wygląd, nic się nie uruchamia) ----------
const KEYWORDS = new Set([
  "auto", "int", "bool", "void", "char", "const", "constexpr", "return", "struct", "class",
  "template", "typename", "using", "namespace", "if", "else", "for", "while", "static",
  "mutable", "this", "public", "private", "explicit", "decltype", "long", "double",
  "static_cast", "true", "false", "nullptr", "operator", "noexcept", "unsigned"
]);

function escapeHtml(s) {
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function highlightCpp(src) {
  const re = /(\/\/[^\n]*)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])')|(#\s*\w+)|(\b\d+(?:\.\d+)?\b)|(\bstd\b)|([A-Za-z_]\w*)/g;
  let out = "";
  let last = 0;
  let m;
  while ((m = re.exec(src)) !== null) {
    out += escapeHtml(src.slice(last, m.index));
    const t = escapeHtml(m[0]);
    if (m[1]) out += `<span class="tok-com">${t}</span>`;
    else if (m[2]) out += `<span class="tok-str">${t}</span>`;
    else if (m[3]) out += `<span class="tok-pre">${t}</span>`;
    else if (m[4]) out += `<span class="tok-num">${t}</span>`;
    else if (m[5]) out += `<span class="tok-std">${t}</span>`;
    else if (KEYWORDS.has(m[0])) out += `<span class="tok-kw">${t}</span>`;
    else out += t;
    last = re.lastIndex;
  }
  out += escapeHtml(src.slice(last));
  return out;
}

function dedent(text) {
  const lines = text.replace(/\r/g, "").split("\n");
  while (lines.length && lines[0].trim() === "") lines.shift();
  while (lines.length && lines[lines.length - 1].trim() === "") lines.pop();
  const indents = lines.filter((l) => l.trim()).map((l) => l.match(/^ */)[0].length);
  const min = indents.length ? Math.min(...indents) : 0;
  return lines.map((l) => l.slice(min)).join("\n");
}

function makeCodeBlock(text, isOutput) {
  const wrap = document.createElement("div");
  wrap.className = "code-wrap";
  const pre = document.createElement("pre");
  if (isOutput) pre.className = "output";
  const code = document.createElement("code");
  if (isOutput) code.textContent = text;
  else code.innerHTML = highlightCpp(text);
  pre.appendChild(code);
  wrap.appendChild(pre);
  if (!isOutput) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.textContent = "📋 kopiuj";
    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(text);
        btn.textContent = "✔ skopiowane :3";
      } catch {
        btn.textContent = "✖ nie wyszło";
      }
      setTimeout(() => (btn.textContent = "📋 kopiuj"), 1500);
    });
    wrap.appendChild(btn);
  }
  return wrap;
}

// <script type="text/plain" data-cpp> / data-out  ->  ładny blok kodu
document.querySelectorAll('script[type="text/plain"][data-cpp], script[type="text/plain"][data-out]').forEach((s) => {
  const block = makeCodeBlock(dedent(s.textContent), s.hasAttribute("data-out"));
  s.replaceWith(block);
});

// ---------- Podgląd pełnych programów z examples/ ----------
document.querySelectorAll(".example-btn[data-preview]").forEach((btn) => {
  btn.addEventListener("click", async () => {
    const name = btn.dataset.preview;
    const target = document.getElementById("target-" + name);
    if (!target) return;
    if (target.childElementCount) {
      target.innerHTML = "";
      btn.textContent = "👀 Pokaż cały program";
      return;
    }
    btn.textContent = "⏳ Ładuję...";
    try {
      const src = await fetch(`examples/${name}.cpp`).then((r) => {
        if (!r.ok) throw new Error(r.status);
        return r.text();
      });
      target.appendChild(makeCodeBlock(src.replace(/\r/g, "").trimEnd(), false));
      if (btn.dataset.expected !== "no") {
        const out = await fetch(`expected/${name}.txt`).then((r) => (r.ok ? r.text() : ""));
        if (out) target.appendChild(makeCodeBlock(out.replace(/\r/g, "").trimEnd(), true));
      }
      btn.textContent = "🙈 Schowaj program";
    } catch {
      const hint = location.protocol === "file:"
        ? "Podgląd wymaga serwera HTTP (przeglądarka blokuje fetch z file://). Użyj przycisku pobierania obok."
        : "Nie udało się wczytać pliku. Pobierz go przyciskiem obok.";
      target.innerHTML = `<p class="warn">${hint}</p>`;
      btn.textContent = "👀 Pokaż cały program";
    }
  });
});

// ---------- Tryb nauki + motyw jasny/ciemny (domyślnie systemowy) ----------
(function initCalmMode() {
  const btn = document.getElementById("chaos-btn");
  const themeBtn = document.getElementById("theme-btn");
  if (!btn) return;
  const apply = (calm) => {
    document.body.classList.toggle("calm", calm);
    btn.textContent = calm ? "🌈 Włącz chaos z powrotem" : "🐱 Wyłącz chaos (dla osób, które chcą się skupić)";
    if (calm) document.title = CALM_TITLE;
  };
  let calm = localStorage.getItem("bind-calm") === "1";
  apply(calm);
  btn.addEventListener("click", () => {
    calm = !calm;
    localStorage.setItem("bind-calm", calm ? "1" : "0");
    apply(calm);
  });

  if (!themeBtn) return;
  const mq = window.matchMedia("(prefers-color-scheme: dark)");
  let savedTheme = localStorage.getItem("bind-theme"); // "light" | "dark" | null (system)
  const effectiveTheme = () => savedTheme || (mq.matches ? "dark" : "light");
  const applyTheme = () => {
    if (savedTheme === "light" || savedTheme === "dark") {
      document.body.dataset.theme = savedTheme;
    } else {
      delete document.body.dataset.theme;
    }
    const isDark = effectiveTheme() === "dark";
    themeBtn.textContent = isDark ? "☀️ Jasny motyw" : "🌙 Ciemny motyw";
  };
  applyTheme();
  mq.addEventListener("change", applyTheme);
  themeBtn.addEventListener("click", () => {
    savedTheme = effectiveTheme() === "dark" ? "light" : "dark";
    localStorage.setItem("bind-theme", savedTheme);
    applyTheme();
  });
})();

// ---------- Skaczący Maxwell (DVD screensaver, za treścią) ----------
(function initDvd() {
  const el = document.getElementById("dvd-maxwell");
  if (!el || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  let x = 40, y = 120, dx = 1, dy = 1, last = null;
  const speed = 140;
  function step(t) {
    if (last === null) last = t;
    const dt = Math.min((t - last) / 1000, 0.1);
    last = t;
    if (!document.body.classList.contains("calm")) {
      const w = el.offsetWidth || 110, h = el.offsetHeight || 110;
      x += dx * speed * dt;
      y += dy * speed * dt;
      if (x <= 0) { x = 0; dx = 1; }
      if (x >= window.innerWidth - w) { x = window.innerWidth - w; dx = -1; }
      if (y <= 0) { y = 0; dy = 1; }
      if (y >= window.innerHeight - h) { y = window.innerHeight - h; dy = -1; }
      el.style.transform = `translate3d(${x}px, ${y}px, 0) scaleX(${dx > 0 ? 1 : -1})`;
    }
    requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
})();