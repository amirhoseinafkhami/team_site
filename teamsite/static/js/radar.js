/* نمودار رادار مهارت‌ها از روی عناصر .skill ساخته می‌شود (بدون کتابخانه) */
(function () {
  const g = document.querySelector("[data-radar]");
  if (!g) return;
  const rows = [...document.querySelectorAll(".skill[data-level]")].slice(0, 6);
  if (rows.length < 3) { g.closest(".card").hidden = true; return; }
  const NS = "http://www.w3.org/2000/svg", n = rows.length, C = 100, R = 75;
  const pt = (i, r) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [C + r * Math.cos(a), C + r * Math.sin(a)]; };
  const el = (tag, attrs) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); g.appendChild(e); return e; };
  const poly = r => rows.map((_, i) => pt(i, r).join(",")).join(" ");

  [.33, .66, 1].forEach(k => el("polygon", { points: poly(R * k), fill: "none", stroke: "var(--line)" }));
  rows.forEach((row, i) => {
    const [x, y] = pt(i, R); el("line", { x1: C, y1: C, x2: x, y2: y, stroke: "var(--line)" });
    const [lx, ly] = pt(i, R + 14);
    el("text", { x: lx, y: ly, "text-anchor": "middle", "font-size": 9, fill: "var(--muted)" }).textContent = row.dataset.name;
  });
  el("polygon", { points: rows.map((r, i) => pt(i, R * (+r.dataset.level) / 100).join(",")).join(" "),
    fill: "var(--accent)", "fill-opacity": ".25", stroke: "var(--accent)", "stroke-width": 2 });
})();
