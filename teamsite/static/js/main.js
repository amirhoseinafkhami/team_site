/* رفتارهای مشترک همه صفحات: تم، لودر، کارسر، نمایش هنگام اسکرول، شمارنده، نوار مهارت، چاپ */
(function () {
  const root = document.documentElement;
  const lang = root.lang;

  // تم تیره/روشن
  const tbtn = document.getElementById("theme-toggle");
  if (tbtn) tbtn.addEventListener("click", () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("theme", next); } catch (e) {}
  });

  // لودر ورودی
  const loader = document.getElementById("loader");
  const hide = () => loader && setTimeout(() => loader.classList.add("hide"), 450);
  if (document.readyState === "complete") hide(); else window.addEventListener("load", hide);

  // کارسر سفارشی (فقط ماوس‌های دقیق، نه لمسی)
  if (matchMedia("(hover:hover) and (pointer:fine)").matches && !matchMedia("(prefers-reduced-motion:reduce)").matches) {
    root.classList.add("has-cursor");
    const dot = document.querySelector(".cursor-dot"), ring = document.querySelector(".cursor-ring");
    let x = 0, y = 0, rx = 0, ry = 0;
    addEventListener("mousemove", e => { x = e.clientX; y = e.clientY; dot.style.transform = `translate(${x}px,${y}px)`; });
    (function loop() { rx += (x - rx) * .18; ry += (y - ry) * .18; ring.style.transform = `translate(${rx}px,${ry}px)`; requestAnimationFrame(loop); })();
    document.addEventListener("mouseover", e => ring.classList.toggle("big", !!e.target.closest("a,button,.panel")));
  }

  // نمایش هنگام اسکرول + شمارنده + نوار مهارت
  const fmt = n => n.toLocaleString(lang === "fa" ? "fa-IR" : "en-US");
  function animateCount(el) {
    const target = +el.dataset.count || 0, t0 = performance.now(), dur = 1400;
    (function step(t) {
      const p = Math.min((t - t0) / dur, 1);
      el.textContent = fmt(Math.round(target * (1 - Math.pow(1 - p, 3))));
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (!en.isIntersecting) return;
    const el = en.target; el.classList.add("in"); io.unobserve(el);
    el.querySelectorAll("[data-count]").forEach(animateCount);
    el.querySelectorAll(".skill").forEach(s => { s.querySelector(".bar i").style.width = s.dataset.level + "%"; });
  }), { threshold: .15 });
  document.querySelectorAll(".reveal").forEach(el => io.observe(el));
  // اولین کارت‌های رزومه که بالای صفحه‌اند
  document.querySelectorAll(".skill").forEach(s => { s.style.setProperty("--w", s.dataset.level + "%"); s.querySelector(".bar i").style.setProperty("--w", s.dataset.level + "%"); });

  // دکمه چاپ / ذخیره PDF
  document.querySelectorAll("[data-print]").forEach(b => b.addEventListener("click", () => window.print()));
})();
