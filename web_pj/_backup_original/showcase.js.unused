// ===== PelNavPlan showcase – interactions =====
document.addEventListener("DOMContentLoaded", () => {
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => document.querySelectorAll(s);

  // ---- Reveal sections on scroll (+ เริ่ม animation ส่วน progress ตอนเห็น) ----
  let progressStarted = false;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      en.target.classList.add("visible");
      if (en.target.id === "progress" && !progressStarted) { progressStarted = true; startProgress(); }
      io.unobserve(en.target);
    });
  }, { threshold: 0.12 });
  $$(".reveal").forEach((s) => io.observe(s));

  function startProgress() {
    const ring = $("#ringFg");
    const pct = Number(ring.dataset.pct);
    ring.style.strokeDashoffset = 2 * Math.PI * 52 * (1 - pct / 100);
    let n = 0;
    const t = setInterval(() => {
      n = Math.min(pct, n + 1);
      $("#ringNum").textContent = n;
      if (n >= pct) clearInterval(t);
    }, 1600 / Math.max(pct, 1));
    $$(".fill").forEach((f, i) => setTimeout(() => (f.style.width = f.dataset.pct + "%"), 150 * i));
  }

  // ---- Floating nav: โผล่เมื่อเลื่อนพ้น hero + ไฮไลต์ section ปัจจุบัน ----
  const nav = $("#nav");
  const toTop = $("#toTop");
  const links = [...$$(".nav-links a")];
  const targets = links.map((a) => $(a.getAttribute("href")));
  window.addEventListener("scroll", () => {
    const y = window.scrollY;
    nav.classList.toggle("show", y > window.innerHeight * 0.6);
    toTop.classList.toggle("show", y > 600);
    let cur = -1;
    targets.forEach((t, i) => { if (t && t.getBoundingClientRect().top < 140) cur = i; });
    links.forEach((a, i) => a.classList.toggle("active", i === cur));
  }, { passive: true });
  toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

  // ---- Abstract อ่านต่อ / ย่อ ----
  const abs = $("#absText"), absBtn = $("#absToggle");
  absBtn.addEventListener("click", () => {
    const collapsed = abs.classList.toggle("clamp");
    absBtn.classList.toggle("open", !collapsed);
    absBtn.firstChild.textContent = collapsed ? "อ่านต่อ " : "ย่อ ";
  });

  // ---- ลิงก์ที่ยังไม่มี ----
  $$(".link-card.soon").forEach((a) => a.addEventListener("click", (e) => e.preventDefault()));

  // ---- Workflow steps ----
  const steps = $$(".step"), details = $$(".detail");
  steps.forEach((st) => st.addEventListener("click", () => {
    steps.forEach((x) => x.classList.toggle("active", x === st));
    details.forEach((d) => d.classList.toggle("hidden", d.dataset.idx !== st.dataset.idx));
  }));

  // ---- Milestone carousel ----
  const track = $("#track"), slides = [...track.children], dotsBox = $("#dots");
  slides.forEach((_, i) => {
    const b = document.createElement("button");
    b.setAttribute("aria-label", `สไลด์ ${i + 1}`);
    b.addEventListener("click", () => goTo(i));
    dotsBox.appendChild(b);
  });
  const dots = [...dotsBox.children];
  const stepW = () => slides[0].getBoundingClientRect().width + 20;
  const current = () => Math.round(track.scrollLeft / stepW());
  const maxIdx = () => Math.round((track.scrollWidth - track.clientWidth) / stepW());
  function goTo(i) {
    if (i > maxIdx()) i = 0;
    if (i < 0) i = maxIdx();
    track.scrollTo({ left: i * stepW(), behavior: "smooth" });
  }
  const syncDots = () => dots.forEach((d, i) => d.classList.toggle("active", i === current()));
  track.addEventListener("scroll", syncDots, { passive: true });
  $("#nextBtn").addEventListener("click", () => goTo(current() + 1));
  $("#prevBtn").addEventListener("click", () => goTo(current() - 1));
  syncDots();

  // เลื่อนอัตโนมัติ หยุดเมื่อเอาเมาส์ชี้
  let auto = setInterval(() => goTo(current() + 1), 4000);
  track.parentElement.addEventListener("mouseenter", () => clearInterval(auto));
  track.parentElement.addEventListener("mouseleave", () => { auto = setInterval(() => goTo(current() + 1), 4000); });
});
