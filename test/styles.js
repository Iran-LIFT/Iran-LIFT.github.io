/* Style preview for the Iran-LIFT test page.
   The switcher reloads the page with ?style=<name>, so every style starts from the
   same untouched page. "current" changes nothing. The other styles get a new header,
   a new line-icon set on every section, and one extra piece each (see below). */
(function () {
  "use strict";
  const root = document.documentElement;
  const style = root.dataset.style || "current";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---------- switcher ---------- */
  $$(".style-bar [data-set]").forEach((b) => {
    b.setAttribute("aria-pressed", String(b.dataset.set === style));
    b.addEventListener("click", () => {
      try { localStorage.setItem("iranlift-style", b.dataset.set); } catch (e) {}
      const u = new URL(location.href);
      u.searchParams.set("style", b.dataset.set);
      location.href = u.toString();
    });
  });
  if (style === "current") return;

  /* ---------- icons, drawn for this site (24px grid, 1.6 stroke) ---------- */
  const A = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"';
  const ICONS = {
    what: `<svg ${A}><circle cx="5" cy="7" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="13" r="2.4"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="18" r="2"/><path d="M6.7 8.2 10.2 11.6M17.3 7.2 13.8 11.5M7.6 17.9 10.3 14.6M16.4 16.8 13.8 14.6"/></svg>`,
    who: `<svg ${A}><circle cx="9" cy="8" r="3"/><path d="M3.5 19c.6-3.2 2.9-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.3"/><path d="M15.6 13.6c2.4-.3 4.4 1.2 4.9 4.4"/></svg>`,
    bio: `<svg ${A}><path d="M8 3c0 4 8 5 8 9s-8 5-8 9"/><path d="M16 3c0 4-8 5-8 9s8 5 8 9"/><path d="M9.2 6.5h5.6M9.2 17.5h5.6M10.5 9.5h3M10.5 14.5h3"/></svg>`,
    gain: `<svg ${A}><path d="M4 19h16"/><path d="M6 15l4-4 3 3 5-6"/><path d="M14.5 8H18v3.5"/></svg>`,
    stages: `<svg ${A}><path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5 12 21l9-4.5"/></svg>`,
    stations: `<svg ${A}><circle cx="5" cy="18" r="2"/><circle cx="19" cy="6" r="2"/><path d="M7 18h6a3 3 0 0 0 0-6h-2a3 3 0 0 1 0-6h6"/></svg>`,
    wait: `<svg ${A}><path d="M7 3h10M7 21h10"/><path d="M8 3c0 5 8 6 8 9s-8 4-8 9"/><path d="M16 3c0 5-8 6-8 9"/><path d="M10 18.5h4"/></svg>`,
    fields: `<svg ${A}><path d="M12 3v9h9"/><path d="M20.5 15.5A9 9 0 1 1 8.5 3.7"/><path d="M15 3.5a9 9 0 0 1 5.5 5.5H15z"/></svg>`,
    run: `<svg ${A}><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/></svg>`,
    questions: `<svg ${A}><path d="M4 5h16v11H9l-4 3.5V16H4z"/><path d="M10 9a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.4"/><circle cx="12" cy="14" r=".5" fill="currentColor"/></svg>`,
    register: `<svg ${A}><path d="M4 20h4L19 9a2.1 2.1 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>`,
    arrow: `<svg ${A}><path d="M5 12h14M13 6l6 6-6 6"/></svg>`,
  };
  $$("main section[id]").forEach((sec) => {
    const h = $("h2", sec);
    const svg = ICONS[sec.id];
    if (!h || !svg) return;
    const i = document.createElement("span");
    i.className = "sicon";
    i.innerHTML = svg;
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
      <a class="nbrand" href="../"><span class="nmark">${$(".masthead .mark")?.innerHTML || "Iran-LIFT"}</span><span class="nsub">Bio-Related Fields</span></a>
      <nav class="nnav" aria-label="Sections">${nav}</nav>
      <a class="ncta" href="${form}" target="_blank" rel="noopener noreferrer">Join${ICONS.arrow}</a>
    </div>`;
  $(".masthead")?.replaceWith(head);
  $("#railbar")?.remove();

  const hero = $(".hero .wrap");

  /* ---------- Institute: a science figure beside the headline ---------- */
  if (style === "institute" && hero) {
    const fig = document.createElement("div");
    fig.className = "hero-fig";
    fig.setAttribute("aria-hidden", "true");
    let cells = "";
    const pts = [[70, 80, 46], [175, 60, 34], [250, 130, 52], [120, 175, 40], [205, 230, 30], [60, 250, 36], [300, 245, 26]];
    pts.forEach(([x, y, r], i) => {
      cells += `<circle cx="${x}" cy="${y}" r="${r}" class="cell"/><circle cx="${x + r * 0.15}" cy="${y - r * 0.1}" r="${r * 0.36}" class="nuc${i % 3 ? "" : " hot"}"/>`;
    });
    fig.innerHTML = `<svg viewBox="0 0 360 300">${cells}</svg>`;
    hero.append(fig);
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
    const kicker = document.createElement("p");
    kicker.className = "pkicker";
    kicker.textContent = "Iran-LIFT  /  Bio-Related Fields  /  Stage 1: GoNDISHAPUR";
    hero?.prepend(kicker);
  }

  /* ---------- Journal: a kicker line above the headline ---------- */
  if (style === "journal" && hero) {
    const k = document.createElement("p");
    k.className = "jkicker";
    k.textContent = "Stage 1 · GoNDISHAPUR · Station 5 of 21";
    hero.prepend(k);
  }

  /* ---------- Heritage: researchers linked by shared keywords ---------- */
  if (style === "heritage" && hero) {
    let seed = 7;
    const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const W = 1200, H = 520, N = 46, nodes = [];
    for (let i = 0; i < N; i++) nodes.push([rnd() * W, rnd() * H, rnd() < 0.18]);
    let lines = "";
    nodes.forEach((a, i) => nodes.slice(i + 1).forEach((b) => {
      const d = Math.hypot(a[0] - b[0], a[1] - b[1]);
      if (d < 170) lines += `<line x1="${a[0] | 0}" y1="${a[1] | 0}" x2="${b[0] | 0}" y2="${b[1] | 0}"/>`;
    }));
    const dots = nodes.map(([x, y, red], i) => `<circle cx="${x | 0}" cy="${y | 0}" r="${red ? 6 : 3.5}" class="${red ? "nr" : "ng"}" style="--d:${(i % 9) * 0.4}s"/>`).join("");
    const net = document.createElement("div");
    net.className = "hnet";
    net.setAttribute("aria-hidden", "true");
    net.innerHTML = `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice"><g class="nl">${lines}</g>${dots}</svg>`;
    $(".hero").prepend(net);
    const band = document.createElement("div");
    band.className = "girih";
    band.setAttribute("aria-hidden", "true");
    $(".hero").after(band);
  }
})();
