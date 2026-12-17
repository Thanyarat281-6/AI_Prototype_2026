// ===== PelNavPlan dashboard – interactions =====
document.addEventListener("DOMContentLoaded", () => {
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => document.querySelectorAll(s);

  // ---- Dark mode (จำค่าไว้ในเบราว์เซอร์) ----
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
  };
  const themeBtn = $("#themeToggle");
  const applyTheme = (dark) => {
    document.body.classList.toggle("dark", dark);
    themeBtn.textContent = dark ? "☀️" : "🌙";
  };
  applyTheme(store.get("pnp-theme") === "dark");
  themeBtn.addEventListener("click", () => {
    const dark = !document.body.classList.contains("dark");
    applyTheme(dark);
    store.set("pnp-theme", dark ? "dark" : "light");
  });

  // ---- Progress ring + number ----
  const ring = $("#ringFg");
  const pct = Number(ring.dataset.pct);
  const circ = 2 * Math.PI * 52;
  requestAnimationFrame(() => {
    ring.style.strokeDashoffset = circ * (1 - pct / 100);
  });
  let n = 0;
  const num = $("#ringNum");
  const timer = setInterval(() => {
    n = Math.min(pct, n + 1);
    num.textContent = n;
    if (n >= pct) clearInterval(timer);
  }, 1400 / Math.max(pct, 1));

  // ---- Progress bars ----
  setTimeout(() => {
    $$(".fill").forEach((f) => (f.style.width = f.dataset.pct + "%"));
  }, 150);

  // ---- Task board filter ----
  const updateCounts = () => {
    $$(".cnt").forEach((c) => {
      const col = c.closest(".col");
      c.textContent = `(${col.querySelectorAll(".task:not(.hide)").length})`;
    });
  };
  $$("#filters .chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      $$("#filters .chip").forEach((c) => c.classList.remove("active"));
      chip.classList.add("active");
      const who = chip.dataset.owner;
      $$(".task").forEach((t) => {
        // งานของแต่ละคนรวมงานที่ "ทำด้วยกัน" ด้วย
        const show =
          who === "all" ||
          t.dataset.owner === who ||
          ((who === "w" || who === "t") && t.dataset.owner === "both");
        t.classList.toggle("hide", !show);
      });
      updateCounts();
    });
  });
  updateCounts();
});
