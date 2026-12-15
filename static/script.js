document.addEventListener("DOMContentLoaded", () => {
  // Dark mode (remember choice)
  const themeBtn = document.getElementById("themeBtn");
  try { if (localStorage.getItem("cvTheme") === "dark") document.body.classList.add("dark"); } catch (e) {}
  themeBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    try { localStorage.setItem("cvTheme", document.body.classList.contains("dark") ? "dark" : "light"); } catch (e) {}
  });

  // About: see more / see less
  const about = document.getElementById("aboutText");
  const moreBtn = document.getElementById("moreBtn");
  moreBtn.addEventListener("click", () => {
    const open = about.classList.toggle("open");
    moreBtn.textContent = open ? "see less" : "…see more";
  });

  // Connect button
  const connectBtn = document.getElementById("connectBtn");
  connectBtn.addEventListener("click", () => {
    const pending = connectBtn.textContent === "Pending";
    connectBtn.textContent = pending ? "Connect" : "Pending";
  });

  // Skill tabs
  const tabs = document.querySelectorAll(".tab");
  const skills = document.querySelectorAll(".skill");
  tabs.forEach(tab => tab.addEventListener("click", () => {
    tabs.forEach(t => t.classList.remove("active"));
    tab.classList.add("active");
    const g = tab.dataset.group;
    skills.forEach(s => s.classList.toggle("hidden", g !== "all" && s.dataset.group !== g));
  }));

  // Animate skill bars
  setTimeout(() => document.querySelectorAll(".fill").forEach(f => f.style.width = f.dataset.level + "%"), 150);

  // Search filter
  document.getElementById("search").addEventListener("input", e => {
    const q = e.target.value.trim().toLowerCase();
    document.querySelectorAll(".searchable").forEach(el => {
      el.classList.toggle("hidden", q !== "" && !el.textContent.toLowerCase().includes(q));
    });
  });
});
