/* صفحه اصلی: پنل‌ها (هاور/تپ + انیمیشن گسترش) و اسلایدر پروژه‌ها */
(function () {
  const box = document.getElementById("team");
  const panels = box ? [...box.querySelectorAll(".panel")] : [];
  const mobile = () => matchMedia("(max-width:760px)").matches;

  if (mobile() && panels[0]) panels[0].classList.add("open");

  panels.forEach(p => p.addEventListener("click", e => {
    // موبایل: تپ اول پنل را باز می‌کند، تپ دوم می‌رود به رزومه
    if (mobile() && !p.classList.contains("open")) {
      e.preventDefault();
      panels.forEach(x => x.classList.toggle("open", x === p));
      return;
    }
    e.preventDefault();
    const href = p.href;
    p.classList.add("expanding"); box.classList.add("leaving");
    setTimeout(() => { location.href = href; }, matchMedia("(prefers-reduced-motion:reduce)").matches ? 0 : 550);
  }));
  // برگشت با دکمه Back مرورگر (bfcache)
  addEventListener("pageshow", e => { if (e.persisted && box) { box.classList.remove("leaving"); panels.forEach(p => p.classList.remove("expanding")); } });

  // اسلایدر: جهت اسکرول در RTL معکوس است
  const slider = document.getElementById("slider");
  if (slider) document.querySelectorAll("[data-slide]").forEach(b => b.addEventListener("click", () => {
    const rtl = getComputedStyle(slider).direction === "rtl";
    const step = slider.querySelector(".slide").getBoundingClientRect().width + 16;
    slider.scrollBy({ left: (+b.dataset.slide) * step * (rtl ? -1 : 1), behavior: "smooth" });
  }));
})();
