/* Iran-LIFT site style (Atlas). Builds the header from the page's own section list, adds
   the site's line icons to every section, the station strip in the hero, and the line
   globe linking places where the team works. Without JS the page still reads in full. */
(function () {
  "use strict";
  const root = document.documentElement;
  const style = root.dataset.style || "paper";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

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
  if (total && facts) {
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

})();
