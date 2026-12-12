/* Site styles for Iran-LIFT. The live page uses the style set in build.py (LIVE_STYLE);
   the test page adds a dropdown to compare them all.
   The dropdown reloads the page with ?style=<name>, so every style starts from the same
   untouched page. "paper" is the live look and changes nothing. Every other style gets a
   new header and the site's own line-icon set, plus one signature piece each:
   Institute (cell figure), Atlas (line globe), Portal (side menu), Microscopy (fluorescence
   field), Journal (kicker), Nordic (horizon drawing), Story (chapters and scroll reveal),
   Heritage (researcher network and pattern band). */
(function () {
  "use strict";
  const root = document.documentElement;
  const style = root.dataset.style || "paper";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- switcher ---------- */
  const sel = $("[data-style-select]");
  if (sel) {
    sel.value = style; /* the change itself is handled inline on the select, so it works even from cache */
  }
  if (style === "paper") return;

  /* ---------- icons drawn for this site (24px grid, 1.6 stroke) ---------- */
  const A = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"';
  const ICONS = {
    what: `<svg ${A}><circle cx="5" cy="7" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="13" r="2.4"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="18" r="2"/><path d="M6.7 8.2 10.2 11.6M17.3 7.2 13.8 11.5M7.6 17.9 10.3 14.6M16.4 16.8 13.8 14.6"/></svg>`,
    who: `<svg ${A}><circle cx="9" cy="8" r="3"/><path d="M3.5 19c.6-3.2 2.9-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.3"/><path d="M15.6 13.6c2.4-.3 4.4 1.2 4.9 4.4"/></svg>`,
    bio: `<svg ${A}><path d="M8 3c0 4 8 5 8 9s-8 5-8 9"/><path d="M16 3c0 4-8 5-8 9s8 5 8 9"/><path d="M9.2 6.5h5.6M9.2 17.5h5.6M10.5 9.5h3M10.5 14.5h3"/></svg>`,
    gain: `<svg ${A}><path d="M4 19h16"/><path d="M6 15l4-4 3 3 5-6"/><path d="M14.5 8H18v3.5"/></svg>`,
    stages: `<svg ${A}><path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5 12 21l9-4.5"/></svg>`,
    stations: `<svg ${A}><circle cx="5" cy="18" r="2"/><circle cx="19" cy="6" r="2"/><path d="M7 18h6a3 3 0 0 0 0-6h-2a3 3 0 0 1 0-6h6"/></svg>`,
    wait: `<svg ${A}><path d="M6 3h12M6 21h12"/><path d="M7.5 3v2.6a4.5 4.5 0 0 0 2 3.7L12 12l2.5 2.7a4.5 4.5 0 0 1 2 3.7V21"/><path d="M16.5 3v2.6a4.5 4.5 0 0 1-2 3.7L12 12l-2.5 2.7a4.5 4.5 0 0 0-2 3.7V21"/><path d="M9.5 19.5h5"/></svg>`,
    fields: `<svg ${A}><path d="M12 3v9h9"/><path d="M20.5 15.5A9 9 0 1 1 8.5 3.7"/><path d="M15 3.5a9 9 0 0 1 5.5 5.5H15z"/></svg>`,
    run: `<svg ${A}><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/></svg>`,
    questions: `<svg ${A}><path d="M4 5h16v11H9l-4 3.5V16H4z"/><path d="M10 9a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.4"/><circle cx="12" cy="14" r=".5" fill="currentColor"/></svg>`,
    outputs: `<svg ${A}><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M10 12h5M10 15.5h5"/></svg>`,
    register: `<svg ${A}><path d="M4 20h4L19 9a2.1 2.1 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>`,
    arrow: `<svg ${A}><path d="M5 12h14M13 6l6 6-6 6"/></svg>`,
  };
  $$("main section[id]").forEach((sec) => {
    const h = $("h2", sec);
    if (!h || !ICONS[sec.id]) return;
    const i = document.createElement("span");
    i.className = "sicon";
    i.innerHTML = ICONS[sec.id];
    h.prepend(i);
  });

  /* ---------- new header, built from the page's own section list ---------- */
  const links = $$(".rail-links a");
  const keep = ["who", "bio", "gain", "stages", "questions"];
  const nav = links.filter((a) => keep.includes(a.getAttribute("href").slice(1)))
    .map((a) => `<a href="${a.getAttribute("href")}">${a.textContent}</a>`).join("");
  const form = $(".hero .cta")?.getAttribute("href") || "#register";
  const head = document.createElement("header");
  head.className = "nhead";
  head.innerHTML = `<div class="wrap nhead-in">
      <a class="nbrand" href="${location.pathname.includes("/test/") ? "../" : "./"}"><span class="mark nmark">${$(".masthead .mark")?.innerHTML || "Iran-LIFT"}</span><span class="nsub">Bio-Related Fields</span></a>
      <nav class="nnav" aria-label="Sections">${nav}</nav>
      <a class="ncta" href="${form}" target="_blank" rel="noopener noreferrer">Join${ICONS.arrow}</a>
    </div>`;
  $(".masthead")?.replaceWith(head);
  $("#railbar")?.remove();

  /* the stations list waits for the hero trace to finish drawing; these styles have no trace */
  $$(".stns.drawing").forEach((l) => l.classList.remove("drawing"));

  /* the headline names the trace, so styles without it show progress as a strip of 21 stations */
  const nums = $$("#stations .stn-n").map((n) => Math.max(...(n.textContent.match(/\d+/g) || [0]).map(Number)));
  const total = Math.max(0, ...nums);
  const done = $$("#stations .stn.done").length;
  const stns = Array.from({ length: total });
  const facts = $(".hero .facts");
  if (total && facts && !["portal", "journal"].includes(style)) {
    const strip = document.createElement("div");
    strip.className = "hstrip";
    strip.setAttribute("role", "img");
    strip.setAttribute("aria-label", `Stage 1: station ${done} of ${total}`);
    strip.innerHTML = `<span class="hs-dots">${stns.map((_, i) => `<i class="${i < done ? "on" : ""}${i === done - 1 ? " now" : ""}"></i>`).join("")}</span><span class="hs-lbl">Station ${done} of ${total}</span>`;
    facts.after(strip);
  }

  const heroSec = $(".hero");
  const hero = $(".hero .wrap");
  const figure = (cls, svg) => {
    const f = document.createElement("div");
    f.className = "hero-fig " + cls;
    f.setAttribute("aria-hidden", "true");
    f.innerHTML = svg;
    hero.append(f);
  };
  let seed = 11;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  /* ---------- Institute: cells beside the headline ---------- */
  if (style === "institute" && hero) {
    const pts = [[70, 80, 46], [175, 60, 34], [250, 130, 52], [120, 175, 40], [205, 230, 30], [60, 250, 36], [300, 245, 26]];
    figure("cells", `<svg viewBox="0 0 360 300">${pts.map(([x, y, r], i) =>
      `<circle cx="${x}" cy="${y}" r="${r}" class="cell"/><circle cx="${x + r * .15}" cy="${y - r * .1}" r="${r * .36}" class="nuc${i % 3 ? "" : " hot"}"/>`).join("")}</svg>`);
  }

  /* ---------- Atlas: a line globe linking places where the team works ---------- */
  if (style === "atlas" && hero) {
    const R = 150, C = 160, lon0 = 0, lat0 = 22, rad = Math.PI / 180;
    const proj = (lon, lat) => {
      const l = (lon - lon0) * rad, p = lat * rad, p0 = lat0 * rad;
      const cosc = Math.sin(p0) * Math.sin(p) + Math.cos(p0) * Math.cos(p) * Math.cos(l);
      return [C + R * Math.cos(p) * Math.sin(l), C - R * (Math.cos(p0) * Math.sin(p) - Math.sin(p0) * Math.cos(p) * Math.cos(l)), cosc >= 0];
    };
    const line = (pts) => {
      let d = "", pen = false;
      pts.forEach(([lon, lat]) => { const [x, y, v] = proj(lon, lat); if (v) { d += (pen ? "L" : "M") + x.toFixed(1) + " " + y.toFixed(1); pen = true; } else pen = false; });
      return d;
    };
    let grat = "";
    for (let lon = -180; lon < 180; lon += 20) { const pts = []; for (let lat = -90; lat <= 90; lat += 3) pts.push([lon, lat]); grat += `<path d="${line(pts)}"/>`; }
    for (let lat = -60; lat <= 80; lat += 20) { const pts = []; for (let lon = -180; lon <= 180; lon += 3) pts.push([lon, lat]); grat += `<path d="${line(pts)}"/>`; }
    const places = [[24.9, 60.2], [22.3, 60.5], [10.8, 59.9], [4.7, 50.9], [13.4, 38.1], [18.4, -33.9], [-46.6, -23.6]];
    const hub = places[1];
    const arc = (a, b) => {
      const pts = []; for (let t = 0; t <= 1.0001; t += .05) pts.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + Math.sin(Math.PI * t) * 8]);
      return `<path class="arc" d="${line(pts)}"/>`;
    };
    const arcs = places.filter((p) => p !== hub).map((p) => arc(hub, p)).join("");
    const dots = places.map(([lo, la]) => { const [x, y] = proj(lo, la); return `<circle class="pl" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="4.5"/><circle class="halo" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="10"/>`; }).join("");
    figure("globe", `<svg viewBox="0 0 320 320"><circle class="disc" cx="${C}" cy="${C}" r="${R}"/><g class="grat">${grat}</g>${arcs}${dots}</svg>`);
  }

  /* ---------- Portal: side menu with every section ---------- */
  if (style === "portal") {
    const main = $("main");
    const side = document.createElement("aside");
    side.className = "pside";
    side.setAttribute("aria-label", "On this page");
    side.innerHTML = `<p class="pside-h">On this page</p><ul>${links.map((a) => `<li><a href="${a.getAttribute("href")}">${a.textContent}</a></li>`).join("")}</ul>`;
    const body = document.createElement("div");
    body.className = "pbody";
    while (main.firstChild) body.append(main.firstChild);
    main.classList.add("pmain");
    main.append(side, body);
    const k = document.createElement("p");
    k.className = "pkicker";
    k.textContent = "Iran-LIFT  /  Bio-Related Fields  /  Stage 1: GoNDISHAPUR";
    hero?.prepend(k);
  }

  /* ---------- Microscopy: a fluorescence field beside the headline ---------- */
  if (style === "microscopy" && hero) {
    let cells = "", puncta = "";
    for (let i = 0; i < 14; i++) {
      const x = 30 + rnd() * 300, y = 30 + rnd() * 240, r = 20 + rnd() * 22, rot = rnd() * 180;
      cells += `<g transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${rot.toFixed(0)})"><ellipse class="mem" rx="${(r * 1.25).toFixed(0)}" ry="${r.toFixed(0)}"/><ellipse class="nuc" cx="${(r * .1).toFixed(0)}" rx="${(r * .5).toFixed(0)}" ry="${(r * .42).toFixed(0)}"/></g>`;
      for (let j = 0; j < 4; j++) puncta += `<circle class="pun" cx="${(x + (rnd() - .5) * r * 2).toFixed(0)}" cy="${(y + (rnd() - .5) * r * 1.6).toFixed(0)}" r="${(1.2 + rnd() * 1.8).toFixed(1)}"/>`;
    }
    figure("micro", `<svg viewBox="0 0 360 300">
      <defs><filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
      <rect width="360" height="300" class="field"/><g filter="url(#glow)">${cells}${puncta}</g>
      <rect x="282" y="270" width="54" height="4" class="bar"/><text x="309" y="263" class="lbl" text-anchor="middle">20 µm</text>
      <text x="14" y="22" class="lbl">CH1 · CH2 · CH3 · MERGE</text></svg>`);
  }

  /* ---------- Journal: a kicker line above the headline ---------- */
  if (style === "journal" && hero) {
    const k = document.createElement("p");
    k.className = "jkicker";
    k.textContent = "Stage 1 · GoNDISHAPUR · Station 5 of 21";
    hero.prepend(k);
  }

  /* ---------- Nordic: a quiet horizon under the headline ---------- */
  if (style === "nordic" && heroSec) {
    let isl = "";
    [[120, 30, 10], [300, 60, 16], [520, 40, 12], [760, 90, 22], [1010, 50, 13]].forEach(([x, w, h]) => {
      isl += `<path class="isl" d="M${x - w} 140 Q${x} ${140 - h * 2} ${x + w} 140z"/>`;
      for (let t = 0; t < 3; t++) { const tx = x - w * .5 + t * w * .45; isl += `<path class="pine" d="M${tx} ${140 - h * 1.2} l-5 ${h * .9} h10z"/>`; }
    });
    const waves = [150, 160, 172].map((y, i) => `<path class="wave" d="M0 ${y} Q 150 ${y - 3} 300 ${y} T 600 ${y} T 900 ${y} T 1200 ${y}" style="opacity:${.7 - i * .2}"/>`).join("");
    const band = document.createElement("div");
    band.className = "horizon";
    band.setAttribute("aria-hidden", "true");
    band.innerHTML = `<svg viewBox="0 0 1200 190" preserveAspectRatio="xMidYMax slice"><circle class="sun" cx="930" cy="96" r="34"/>${isl}<path class="line" d="M0 140H1200"/>${waves}</svg>`;
    heroSec.append(band);
  }

  /* ---------- Story: chapters, a reading bar and gentle reveal ---------- */
  if (style === "story") {
    const bar = document.createElement("div");
    bar.className = "sbar";
    bar.setAttribute("aria-hidden", "true");
    document.body.append(bar);
    const upd = () => {
      const h = document.documentElement;
      bar.style.transform = `scaleX(${Math.min(1, h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight))})`;
    };
    addEventListener("scroll", upd, { passive: true }); upd();
    let n = 0;
    $$("main section[id]").forEach((sec) => {
      const h = $("h2", sec);
      if (!h) return;
      n += 1;
      const c = document.createElement("span");
      c.className = "chap";
      c.textContent = "Chapter " + String(n).padStart(2, "0");
      h.before(c);
    });
    const cue = document.createElement("a");
    cue.className = "scue";
    cue.href = "#what";
    cue.innerHTML = `Begin the story <svg ${A}><path d="M12 5v14M6 13l6 6 6-6"/></svg>`;
    hero?.append(cue);
    if (!reduce && "IntersectionObserver" in window) {
      const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -12% 0px" });
      $$("main section[id] .wrap").forEach((w) => { w.classList.add("rv"); io.observe(w); });
    }
  }

  /* ---------- Heritage: researchers linked by shared keywords ---------- */
  if (style === "heritage" && heroSec) {
    seed = 7;
    const W = 1200, H = 520, N = 46, nodes = [];
    for (let i = 0; i < N; i++) nodes.push([rnd() * W, rnd() * H, rnd() < .18]);
    let lines = "";
    nodes.forEach((a, i) => nodes.slice(i + 1).forEach((b) => {
      if (Math.hypot(a[0] - b[0], a[1] - b[1]) < 170) lines += `<line x1="${a[0] | 0}" y1="${a[1] | 0}" x2="${b[0] | 0}" y2="${b[1] | 0}"/>`;
    }));
    const dots = nodes.map(([x, y, red], i) => `<circle cx="${x | 0}" cy="${y | 0}" r="${red ? 6 : 3.5}" class="${red ? "nr" : "ng"}" style="--d:${(i % 9) * .4}s"/>`).join("");
    const net = document.createElement("div");
    net.className = "hnet";
    net.setAttribute("aria-hidden", "true");
    net.innerHTML = `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice"><g class="nl">${lines}</g>${dots}</svg>`;
    heroSec.prepend(net);
    const band = document.createElement("div");
    band.className = "girih";
    band.setAttribute("aria-hidden", "true");
    heroSec.after(band);
  }
})();
