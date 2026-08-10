#!/usr/bin/env python3
"""Iran-LIFT site generator. Emits index.html.
Run: python3 build.py   (from the website/ directory)

TO UPDATE THE SITE, edit one thing and rerun. Nothing else needs touching:

  CURRENT      the station the project is on. Drives the hero trace, the pen, the
               rail length, the collapsed tail, and eight sentences of copy.
  FIELDS       the field percentages. Drives both the pie and the ranked bars.
  SNAPSHOT     the date those percentages were circulated.
  DRAFT        True keeps the banner and noindex. Flip to False to publish.
  STEPS        the 21 stations. ROUNDS marks which ones are publication rounds.

Everything derived from these is computed, never typed twice."""

import base64, math, pathlib

HERE = pathlib.Path(__file__).parent
OUT = HERE / "index.html"


def data_url(rel):
    b = (HERE / rel).read_bytes()
    return "data:image/png;base64," + base64.b64encode(b).decode()
FORM = "https://forms.gle/kgE7Gy7crEhZTTxu9"
CTA_LABEL = "Add your keywords"   # the button text, used in all three places
SHOW_EMAIL_LINE = False              # the "if you received our invitation email" line

DRAFT = True      # flip to False on co-founder approval: drops the banner and allows indexing
ARROW = ('<svg class="arw" viewBox="0 0 24 12" aria-hidden="true" focusable="false">'
         '<path d="M0 6h21M16 1l5 5-5 5"/></svg>')

# ---------------------------------------------------------------- content ---

STEPS = [
    (1,  "Invitation email sent"),
    (2,  "Participants fill the form and enter their skills, topics and keywords"),
    (3,  "Enough participants for specific keywords are found"),
    (4,  "Participants with related keywords receive the first round of topics to choose from"),
    (5,  "Selection of participants for each of their chosen topics"),
    (6,  "Selected participants form a topic-specific team"),
    (7,  "Each team assigns tasks, chosen by the participants themselves"),
    (8,  "The outcome of each team-topic is written in peer-review article format"),
    (9,  "Co-authorship positions are assigned based on level of contribution"),
    (10, "All participants read the final draft and approve it"),
    (11, "A preprint goes online, and the paper is submitted to a journal"),
    (12, "Members of successful teams suggest their own topics for the second round"),
    (13, "The suggested topics and required skills go out again to participants in related fields"),
    (14, "Selection of participants for each of their chosen topics"),
    (15, "Steps 6 to 11 repeat for the second round"),
    (21, "Successful participants are supported with mentorship in grant writing, reference "
         "letters, finding research opportunities and next-step positions"),
]
CURRENT = 5                       # the station the project is on. Change this, rerun, done.
SNAPSHOT = "1 March 2026"         # date the field percentages were circulated
INVITE_DATE = "1 March 2026"      # date the invitation email went out

_WORDS = {1:"one",2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine",
          10:"ten",11:"eleven",12:"twelve",13:"thirteen",14:"fourteen",15:"fifteen",
          16:"sixteen",17:"seventeen",18:"eighteen",19:"nineteen",20:"twenty",
          21:"twenty-one"}


def word(n):
    """Spell a station number, for prose and for the SVG description."""
    return _WORDS.get(n, str(n))


def current_step_text():
    """The wording of the station the project is on, taken from STEPS itself."""
    for num, text in STEPS:
        if num == CURRENT:
            return text[0].lower() + text[1:]
    return ""


def rail_split():
    """Kept for reference: the rail is now per-list, so no percentage is needed."""
    nums = [n for n, _ in STEPS]
    return round(sum(1 for n in nums if n <= CURRENT) / len(nums) * 100, 1)

FIELDS = [
    ("Biology / Biomedical Sciences / Bioinformatics / Genetics", 16.5),
    ("Medicine / Clinical Research", 9.2),
    ("Biochemistry / Pharmacology / Toxicology", 6.8),
    ("Computer Science / Software Engineering", 6.1),
    ("Chemistry / Chemical Engineering", 4.6),
    ("Biomedical Engineering / Bioengineering / Biotechnology", 4.5),
    ("Data Science / AI / Machine Learning", 4.5),
    ("Electrical &amp; Computer Engineering", 4.3),
    ("Materials Science / Nanotechnology", 4.3),
    ("Public Health / Epidemiology", 4.2),
    ("Earth / Environmental Sciences", 4.0),
    ("Veterinary Medicine", 4.0),
    ("Civil Engineering", 3.9),
    ("Mechanical Engineering", 3.7),
    ("Mathematics / Statistics", 3.6),
    ("Physics / Astronomy", 3.4),
    ("Robotics / Control / Mechatronics", 3.4),
    ("Energy Systems / Renewable Energy", 3.1),
    ("Aerospace / Space Systems", 3.0),
    ("Cybersecurity / Networks", 3.0),
]

# --------------------------------------------------------------- divisions ---
# Every division is the SAME dict shape. Slots left as None render as
# "to be appointed" — which is how the pages show that each division carries its
# own leadership and its own timeline rather than sharing one. To stand a
# division up, fill in lead, info and station. Nothing else needs changing.
#
#   fields   exact strings from FIELDS. Validated below: every field must belong
#            to exactly one division, so the shares always reconcile.
#   station  the roadmap station this division has reached, or None if it has not
#            started recording. Do not guess this — None is the honest default.
#   lead     None until a real, consenting, named person exists.

DIVISIONS = [
    dict(key="life-health",
         name="Life &amp; Health Sciences",
         short="Life &amp; Health",
         blurb="Biology, medicine, and everything between the bench and the clinic. "
               "The largest division in the registry by a wide margin, and the first to "
               "reach team size.",
         fields=["Biology / Biomedical Sciences / Bioinformatics / Genetics",
                 "Medicine / Clinical Research",
                 "Biochemistry / Pharmacology / Toxicology",
                 "Biomedical Engineering / Bioengineering / Biotechnology",
                 "Public Health / Epidemiology",
                 "Veterinary Medicine"],
         station=CURRENT,
         lead=dict(name="Dr. Ehsan Pashay Ahi",
                   role="Division lead",
                   note="Co-founder, Iran-LIFT",
                   detail="Postdoctoral researcher, Institute of Biomedicine, University "
                          "of Turku, Finland. Previously University of Helsinki.",
                   verify="https://orcid.org/0000-0002-6528-1187",
                   verify_label="orcid.org/0000-0002-6528-1187",
                   email="ehsan.pashayahi@helsinki.fi"),
         info=dict(name="Shayan Jalali",
                   role="Information manager",
                   note="",
                   detail="Bioinformatics and computational biology.",
                   verify="", verify_label="", email=""),
         note=""),

    dict(key="engineering",
         name="Engineering &amp; Technology",
         short="Engineering",
         blurb="The built and moving world: structures, machines, circuits, control "
               "systems and flight.",
         fields=["Electrical &amp; Computer Engineering",
                 "Civil Engineering",
                 "Mechanical Engineering",
                 "Robotics / Control / Mechatronics",
                 "Aerospace / Space Systems"],
         station=None, lead=None, info=None, note=""),

    dict(key="physical-sciences",
         name="Physical Sciences &amp; Mathematics",
         short="Physical Sciences",
         blurb="Matter and measurement: chemistry, materials, physics and the "
               "mathematics underneath all of it.",
         fields=["Chemistry / Chemical Engineering",
                 "Materials Science / Nanotechnology",
                 "Mathematics / Statistics",
                 "Physics / Astronomy"],
         station=None, lead=None, info=None, note=""),

    dict(key="computing",
         name="Computing &amp; Data",
         short="Computing",
         blurb="Software, machine learning, and the security of the networks the rest "
               "of the work runs on.",
         fields=["Computer Science / Software Engineering",
                 "Data Science / AI / Machine Learning",
                 "Cybersecurity / Networks"],
         station=None, lead=None, info=None,
         note="Cybersecurity and networks appears in the March 2026 distribution but is "
              "not one of the twenty options on the registration form; those registrants "
              "entered it themselves."),

    dict(key="earth-energy",
         name="Earth, Environment &amp; Energy",
         short="Earth &amp; Energy",
         blurb="Climate, the environment, and how energy is generated and carried.",
         fields=["Earth / Environmental Sciences",
                 "Energy Systems / Renewable Energy"],
         station=None, lead=None, info=None, note=""),
]


def _check_divisions():
    """Every field belongs to exactly one division, and the shares reconcile.
    A build that would publish a wrong number fails here instead."""
    known = {n for n, _ in FIELDS}
    seen = {}
    for d in DIVISIONS:
        for f in d["fields"]:
            if f not in known:
                raise SystemExit(f"division {d['key']}: unknown field {f!r}")
            if f in seen:
                raise SystemExit(f"field {f!r} is in both {seen[f]} and {d['key']}")
            seen[f] = d["key"]
    missing = known - set(seen)
    if missing:
        raise SystemExit(f"fields in no division: {sorted(missing)}")
    total = round(sum(p for _, p in FIELDS), 1)
    parts = round(sum(div_share(d) for d in DIVISIONS), 1)
    if abs(total - parts) > 0.05:
        raise SystemExit(f"division shares {parts} do not sum to field total {total}")


def div_share(d):
    """Combined share of the registry held by a division's fields."""
    pct = dict(FIELDS)
    return round(sum(pct[f] for f in d["fields"]), 1)


def div_fields(d):
    """A division's fields, largest first, as (name, share) pairs."""
    pct = dict(FIELDS)
    return sorted(((f, pct[f]) for f in d["fields"]), key=lambda x: -x[1])


def div_of(field):
    """The division a field belongs to."""
    for d in DIVISIONS:
        if field in d["fields"]:
            return d
    return None


def div_status(d):
    """recording once a station is claimed, forming until then."""
    return "recording" if d["station"] else "forming"


STAGES = [
    dict(n="1", key="gondishapur", label="GoNDISHAPUR", state="recording",
         state_label="Recording now",
         expansion="<b>G</b>lobal <b>N</b>etwork of <b>D</b>iaspora <b>I</b>ranians in "
                   "<b>S</b>cience &amp; <b>H</b>ealth for <b>A</b>cademic <b>P</b>artnerships "
                   "&amp; <b>U</b>nifying <b>R</b>esearch",
         aim="Build the global network.",
         body="Diaspora-led core teams matched by shared keywords, writing and publishing "
              "together. Two full rounds of articles. Non-Iranian colleagues are welcome as "
              "contributors.",
         deliver="Member directory, mentorship map, chapter leads, partner MoUs, code of "
                 "conduct, priority research themes, and an annual convening with two rounds of articles.",
         icon="stage1-gondishapur.png",
         src="Named for the academy at Gondishapur in Khuzestan, one of the ancient world's "
             "foremost centres of medical learning, which drew displaced scholars from across "
             "three continents."),
    dict(n="2", key="scimorgh", label="Sci-MORGH", state="unrecorded",
         state_label="Not yet recorded",
         expansion="<b>Sci</b>ence <b>M</b>ovement for <b>O</b>pen <b>R</b>esearch, "
                   "<b>G</b>rants &amp; <b>H</b>igh-impact outcomes",
         aim="Turn the network into an output machine.",
         body="Opens to Iranians inside Iran, and prioritises collaborators from the Nowruz "
              "cultural belt and related communities.",
         deliver="Collaborative projects, a preprint and paper pipeline, seed grants, "
                 "grant-writing pods, shared infrastructure, industry partners and visibility.",
         icon="stage2-scimorgh.png",
         src="Named for the Simorgh. In Attar's <i>Conference of the Birds</i>, thirty birds "
             "search the world for it and discover that they themselves are it — "
             "<i>sī murgh</i>, thirty birds."),
    dict(n="3", key="avicenna", label="AVICENNA", state="projected",
         state_label="Projected",
         expansion="<b>A</b>mbitious <b>V</b>ision for <b>I</b>ranian <b>C</b>ollaboration in "
                   "<b>E</b>ngineering, <b>N</b>atural sciences &amp; <b>N</b>ext-gen "
                   "<b>A</b>dvanced technologies",
         aim="Scale into Iran and build a top-tier research hub.",
         body="Requires teams of at least half Iranian or culturally connected members.",
         deliver="Centres of excellence, joint appointments, visiting scholar routes, a "
                 "startup and tech-transfer lane, international consortia, and standards for "
                 "labs, ethics and open science.",
         icon="stage3-avicenna.png",
         src="Named for Ibn Sina, whose <i>Canon of Medicine</i> was a standard text in "
             "European medical schools for six centuries."),
]

PRINCIPLES = [
    ("Non-profit by design", "A community-benefit initiative. No participation fees."),
    ("No fee, ever", "Free at every step. Anyone charging a &ldquo;mandatory fee&rdquo; on "
                          "behalf of Iran-LIFT is unauthorised and should be reported."),
    ("Open and self-evolving", "An open, modular structure, so topics, teams and processes "
                               "evolve on participant input."),
    ("Academic operating model", "Transparent contributions, authorship rules, peer-reviewed "
                                 "outputs."),
    ("Safety-centred participation", "Controlled sharing of contact details, optional anonymity "
                                     "in the early stages."),
    ("Copyright from the start", "Draft text, figures and original materials are covered by "
                                 "copyright and treated as protected from the earliest steps."),
    ("Time-stamped records", "Work is kept in version-controlled, dated records to support "
                             "attribution and deter misuse."),
    ("Headless coordination", "Deliberately not dependent on any single person, so the work "
                              "continues as members rotate."),
    ("Minimal exposure", "The project runs with as small a public surface as possible, to lower "
                         "the risk of unintended data exposure."),
]

# --------------------------------------------------------------- graphics ---

def hero_trace():
    """Horizontal chart-recorder trace, label-free, stopping at the pen."""
    W, H = 1200.0, 214.0
    x0, x1 = 20.0, 1180.0
    base = 176.0
    n = 21
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    amp = [14, 108, 74, 162, 140, 152, 132, 168, 150, 178, 166, 186, 172, 192, 180, 196, 188, 200, 194, 204, 198]

    def y(i):
        return base - amp[i] * 0.86

    pen_i = CURRENT - 1
    # recorded trace: smooth cubic through stations 1..5
    d = f"M {xs[0]:.1f} {y(0):.1f}"
    for i in range(1, pen_i + 1):
        cx = (xs[i - 1] + xs[i]) / 2
        d += f" C {cx:.1f} {y(i-1):.1f} {cx:.1f} {y(i):.1f} {xs[i]:.1f} {y(i):.1f}"

    ticks, nums = [], []
    for i in range(n):
        recorded = i <= pen_i
        cls = "tk on" if recorded else ("tk next" if i == pen_i + 1 else "tk")
        ticks.append(f'<line class="{cls}" x1="{xs[i]:.1f}" y1="{base:.1f}" '
                     f'x2="{xs[i]:.1f}" y2="{base+9:.1f}"/>')
        if i % 2 == 0 or i == pen_i:
            ncls = "num on" if recorded else "num"
            nums.append(f'<text class="{ncls}" x="{xs[i]:.1f}" y="{base+26:.1f}">{i+1}</text>')

    px, py = xs[pen_i], y(pen_i)
    return f'''<svg class="hero-trace" viewBox="0 0 {W:.0f} {H:.0f}"
     preserveAspectRatio="xMinYMid slice" role="img"
     aria-label="A recording trace crossing twenty-one stations and stopping at station {word(CURRENT)}, where the project currently is.">
  <line class="axis" x1="{x0}" y1="{base}" x2="{x1}" y2="{base}"/>
  <line class="feed" x1="{xs[pen_i]:.1f}" y1="{base:.1f}" x2="{x1}" y2="{base:.1f}"/>
  {''.join(ticks)}
  {''.join(nums)}
  <path class="trace-ink" d="{d}"/>
  <line class="pen-drop" x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{base:.1f}"/>
  <circle class="pen-dot" cx="{px:.1f}" cy="{py:.1f}" r="8.5"/>
  <circle class="pen-halo" cx="{px:.1f}" cy="{py:.1f}" r="14"/>
  <text class="blank-note" x="{(xs[pen_i]+x1)/2:.0f}" y="{base-30:.0f}">Stations {CURRENT+1}&#8211;{n} &#183; not yet recorded</text>
</svg>'''


def stage_channels():
    """Three stacked channels on one time axis: recorded, unrecorded, projected."""
    W, H = 1200.0, 168.0
    x0, x1 = 130.0, 1170.0
    lanes = [(46.0, "recording"), (92.0, "unrecorded"), (138.0, "projected")]
    seg = (x1 - x0) / 3
    out = []
    for idx, (yv, state) in enumerate(lanes):
        sx = x0 + seg * idx
        ex = sx + seg
        out.append(f'<line class="lane" x1="{x0}" y1="{yv}" x2="{x1}" y2="{yv}"/>')
        out.append(f'<path class="chan {state}" d="M {sx:.1f} {yv} L {ex:.1f} {yv}"/>')
        out.append(f'<circle class="chan-dot {state}" cx="{sx:.1f}" cy="{yv}" r="5"/>')
        out.append(f'<text class="chan-label" x="{x0-16:.0f}" y="{yv+4:.0f}">'
                   f'{STAGES[idx]["label"]}</text>')
    return f'''<svg class="channels" viewBox="0 0 {W:.0f} {H:.0f}" role="img"
     aria-label="Three stages as three channels on one axis: stage one recorded, stage two not yet recorded, stage three projected.">
  {''.join(out)}
</svg>'''


def division_channels():
    """Five divisions as five channels on one station axis.

    Every lane spans the same twenty-one stations. Only the division that has
    actually reached a station carries ink; the rest are open, unrecorded paper.
    Nothing here is asserted that the sources do not support."""
    W, H = 1200.0, 304.0
    x0, x1 = 300.0, 1030.0
    right = 1184.0
    top, gap = 46.0, 50.0
    n = 21
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    out = []
    for idx, d in enumerate(DIVISIONS):
        y = top + gap * idx
        rec = d["station"]
        on = " on" if rec else ""
        out.append(f'<line class="dlane" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}"/>')
        out.append(f'<text class="dlabel{on}" x="{x0-22:.0f}" y="{y+4:.0f}">{d["short"]}</text>')
        if rec:
            px = xs[rec - 1]
            out.append(f'<path class="dchan" d="M {x0:.1f} {y} L {px:.1f} {y}"/>')
            out.append(f'<circle class="dpen" cx="{px:.1f}" cy="{y}" r="6"/>')
            out.append(f'<text class="dstate on" x="{right}" y="{y+4:.0f}">Station {rec}</text>')
        else:
            out.append(f'<text class="dstate" x="{right}" y="{y+4:.0f}">Forming</text>')

    axis_y = top + gap * len(DIVISIONS) - 16
    ticks, nums = [], []
    for i in range(n):
        ticks.append(f'<line class="dtick" x1="{xs[i]:.1f}" y1="{axis_y}" '
                     f'x2="{xs[i]:.1f}" y2="{axis_y+7:.0f}"/>')
        if i % 4 == 0 or i == n - 1:
            nums.append(f'<text class="dnum" x="{xs[i]:.1f}" y="{axis_y+24:.0f}">{i+1}</text>')

    labels = " and ".join([", ".join(d["short"].replace("&amp;", "and")
                                     for d in DIVISIONS[:-1]),
                           DIVISIONS[-1]["short"].replace("&amp;", "and")])
    lead = next((d for d in DIVISIONS if d["station"]), None)
    said = (f'{lead["short"].replace("&amp;", "and")} has reached station {word(lead["station"])}; '
            'the others have not started recording.') if lead else ''
    return f'''<svg class="dchans" viewBox="0 0 {W:.0f} {H:.0f}" role="img"
     aria-label="Five divisions as five channels across the same twenty-one stations: {labels}. {said}">
  {''.join(out)}
  <line class="dlane" x1="{x0}" y1="{axis_y}" x2="{x1}" y2="{axis_y}"/>
  {''.join(ticks)}
  {''.join(nums)}
  <text class="dnum axis-cap" x="{x0-22:.0f}" y="{axis_y+24:.0f}">Stations</text>
</svg>'''


def division_cards():
    """One card per division, identical slots throughout. The repetition is the
    point: five divisions, five leaderships, five timelines."""
    out = []
    for d in DIVISIONS:
        st = div_status(d)
        lead = d["lead"]
        info = d["info"]
        fl = div_fields(d)
        state = (f'Station {d["station"]} &middot; recording' if d["station"] else "Forming")
        lead_row = (f'<dd><b>{lead["name"]}</b><span class="dnote">{lead["note"]}</span></dd>'
                    if lead else '<dd class="open">To be appointed</dd>')
        info_row = (f'<dd><b>{info["name"]}</b></dd>'
                    if info else '<dd class="open">To be appointed</dd>')
        out.append(f'''<article class="divcard divcard--{st}">
        <p class="mono divstate">{state}</p>
        <h3><a href="divisions/{d['key']}.html">{d['name']}</a></h3>
        <p class="divshare"><span class="num">{div_share(d):.1f}</span><span class="pc">%</span>
          <span class="mono">of the registry</span><span class="mono">{len(fl)} fields</span></p>
        <dl class="divroles">
          <dt class="mono">Division lead</dt>{lead_row}
          <dt class="mono">Information manager</dt>{info_row}
        </dl>
        <p class="divmore"><a href="divisions/{d['key']}.html">Open division {ARROW}</a></p>
      </article>''')
    return "\n".join(out)


def spectrum():
    """Field distribution as a strip readout: one ruled lane per field."""
    lanes = []
    top = FIELDS[0][1]
    for i, (name, pct) in enumerate(FIELDS):
        w = pct / top * 100.0
        if i == 8:
            lanes.append('</div>\n    <details class="more" id="moreFields" open>'
                         '<summary class="mono">The remaining twelve fields</summary>'
                         '\n    <div class="lanes">')
        lanes.append(f'''<div class="lane-row{' peak' if i == 0 else ''}">
      <div class="lane-name">{name}</div>
      <div class="lane-track"><div class="lane-bar" style="--w:{w:.1f}%"></div></div>
      <div class="lane-val">{pct:.1f}<span>%</span></div>
    </div>''')
    lanes.append('</div></details>')
    return '<div class="lanes">' + "\n".join(lanes)


ROUNDS = {6: "Publication round 1 &middot; stations 6&ndash;11",
          15: "Publication round 2 &middot; stations 15&ndash;20, repeating 6&ndash;11"}


def pie():
    """The email's pie, rebuilt: 20 slices, graduated graphite, hover lifts to green."""
    total = sum(v for _, v in FIELDS)
    cx = cy = 216.0
    r = 172.0
    ang = -90.0                      # 12 o'clock, clockwise, largest first
    n = len(FIELDS)
    out = []
    for i, (name, pct) in enumerate(FIELDS):
        sweep = pct / total * 360.0
        a0, a1 = math.radians(ang), math.radians(ang + sweep)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if sweep > 180 else 0
        d = (f"M {cx:.1f} {cy:.1f} L {x0:.2f} {y0:.2f} "
             f"A {r} {r} 0 {large} 1 {x1:.2f} {y1:.2f} Z")
        mid = math.radians(ang + sweep / 2)
        dx, dy = math.cos(mid) * 11, math.sin(mid) * 11
        t = i / (n - 1)                                  # dark = biggest field
        cr = round(0x5C + (0xAF - 0x5C) * t)
        cg = round(0x64 + (0xB7 - 0x64) * t)
        cb = round(0x6A + (0xBD - 0x6A) * t)
        plain = name.replace("&amp;", "and")
        out.append(
            f'<path class="slice{" is-active" if i == 0 else ""}" d="{d}" '
            f'fill="#{cr:02X}{cg:02X}{cb:02X}" '
            f'style="--dx:{dx:.2f}px;--dy:{dy:.2f}px" '
            f'data-name="{plain}" data-pct="{pct:.1f}" data-rank="{i+1}">'
            f'<title>{plain}: {pct:.1f}%</title></path>')
        ang += sweep
    return ('<svg class="pie" viewBox="0 0 432 432" role="img" '
            'aria-label="Share of registered participants by STEM field. '
            'Hover or focus a slice for its name and percentage.">\n  '
            + "\n  ".join(out) + '\n</svg>')


def roadmap():
    rows = []
    for num, text in STEPS:
        span = (num == 15)
        state = "done" if num <= CURRENT else "todo"
        here = num == CURRENT
        label = str(num)
        tag = f'<b class="round-tag">{ROUNDS[num]}</b>' if num in ROUNDS else ""
        pen = '<b class="here-tag">The pen is here</b>' if here else ""
        if num == CURRENT + 1:
            last = STEPS[-1][0]
            rows.append('</ol>\n    <details class="more" id="moreStations" open>'
                        f'<summary class="mono">Stations {CURRENT+1}&ndash;{last} &middot; two '
                        'publication rounds</summary>\n'
                        f'    <ol class="stns stns-rest" role="list" start="{CURRENT+1}">')
        rows.append(f'''<li class="stn {state}{' span' if span else ''}{' here' if here else ''}"{' aria-current="step"' if here else ''}>
      <span class="stn-n">{label}</span>
      <span class="stn-t">{tag}{text}{pen}</span>
    </li>''')
    rows.append('</ol></details>\n    <ol class="stns stns-tail" hidden>')
    return "\n".join(rows)

# ------------------------------------------------------------------- page ---

CSS = r"""
@font-face{font-family:Archivo;src:url(fonts/archivo-latin.woff2)format("woff2");
  font-weight:400 800;font-stretch:100% 125%;font-display:swap}
@font-face{font-family:"Martian Mono";src:url(fonts/martianmono-latin.woff2)format("woff2");
  font-weight:300 600;font-stretch:100%;font-display:swap}

:root{
  --paper:#FBFAF8; --grid-minor:#E7EDE4; --grid-major:#CBD9C7;
  --recording:#0E7C4A; --projected:#D2242B; --unrecorded:#8A9196;
  --graphite:#24282B; --annotation:#646B70;
  --maxw:1240px;
  --mono:"Martian Mono",ui-monospace,monospace;
  --sans:Archivo,system-ui,-apple-system,Segoe UI,sans-serif;
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;background:var(--paper);color:var(--graphite);
  font-family:var(--sans);font-size:1.0625rem;line-height:1.65;
  font-variant-numeric:tabular-nums;
  background-image:
    linear-gradient(to right,var(--grid-minor) 1px,transparent 1px),
    linear-gradient(to bottom,var(--grid-minor) 1px,transparent 1px),
    linear-gradient(to right,var(--grid-major) 1px,transparent 1px),
    linear-gradient(to bottom,var(--grid-major) 1px,transparent 1px);
  background-size:8px 8px,8px 8px,40px 40px,40px 40px;
}
@media (max-width:640px){
  body{background-size:6px 6px,6px 6px,30px 30px,30px 30px}
  h1{font-size:clamp(1.95rem,8.4vw,2.4rem);line-height:1.02}
  .hero .lede{font-size:1rem;line-height:1.55}
  .hero{padding-block:10px 40px}
  .hero .lede{margin-block:0}
  .facts{margin-block-start:12px}
  .readout{margin-block-start:14px}
  .readout-foot{margin-block-start:14px}
  .pen-note{font-size:.94rem}
}

h1,h2,h3{font-family:var(--sans);font-stretch:122%;font-weight:700;
  letter-spacing:-.022em;text-wrap:balance;margin:0}
h1{font-size:clamp(2.05rem,5.6vw,4.5rem);line-height:.99;font-weight:800}
h2{font-size:clamp(1.65rem,3.5vw,2.9rem);line-height:1.06}
h3{font-size:1.16rem;line-height:1.28;font-stretch:96%;font-weight:700}
p{margin:0 0 1.05em;max-width:68ch}
b,strong{font-weight:700}
a{color:inherit}

.mono{font-family:var(--mono);font-size:.72rem;font-weight:400;font-stretch:100%;
  letter-spacing:.11em;text-transform:uppercase;line-height:1.5}

.wrap{max-width:var(--maxw);margin-inline:auto;padding-inline:clamp(20px,5vw,64px)}
section{padding-block:clamp(72px,10vw,128px)}
.rule{border:0;border-top:1px solid var(--grid-major);margin:0}

/* ---------- masthead ---------- */
.masthead{padding-block:22px 0}
.mark{font-family:var(--sans);font-stretch:125%;font-weight:800;font-style:italic;
  font-size:1.5rem;letter-spacing:-.03em;text-decoration:none;display:inline-block}
.mark .l,.mark .i{color:var(--recording)}
.mark .f,.mark .t{color:var(--projected)}
.mark .ir{color:var(--graphite);margin-inline-end:.16em}

/* ---------- hero ---------- */
.hero{padding-block:clamp(18px,2.4vw,32px) clamp(48px,7vw,88px)}
.hero h1{margin-block:0 clamp(15px,1.8vw,22px);max-width:19ch}
.hero .lede{font-size:clamp(1.02rem,1.55vw,1.24rem);color:var(--annotation);
  max-width:54ch;margin-block:0}
.facts{display:flex;flex-wrap:wrap;gap:6px 0;list-style:none;padding:0;
  margin:clamp(14px,1.8vw,20px) 0 0;color:var(--annotation)}
.facts li{padding-inline:14px;border-inline-start:1px solid var(--grid-major)}
.facts li:first-child{padding-inline-start:0;border-inline-start:0}
@media (max-width:640px){
  .facts{gap:4px 18px}
  .facts li{padding-inline:0;border-inline-start:0}
  .facts li+li::before{content:"\00B7";margin-inline-end:18px;opacity:.6}
}

.readout{margin-block:clamp(16px,2.2vw,26px) 0;position:relative}
.readout-foot{display:flex;flex-wrap:wrap;gap:18px clamp(24px,4vw,56px);
  align-items:flex-start;justify-content:space-between;
  margin-block-start:clamp(16px,2.2vw,24px)}
.readout-act{flex:none}
.cta-dest{color:var(--annotation);margin:10px 0 0}
@media (max-width:640px){.readout-foot{display:block}.readout-act{margin-block-start:20px}}
.blank-note-m{display:none;color:var(--annotation);margin:10px 0 0}
@media (max-width:700px){.blank-note-m{display:block}}
.blank-note{font-family:var(--mono);font-size:11px;letter-spacing:.1em;
  text-transform:uppercase;fill:var(--annotation);text-anchor:middle}
.hero-trace{inline-size:100%;display:block;aspect-ratio:1200/214}
@media (max-width:700px){.hero-trace{aspect-ratio:300/168}}
.axis{stroke:var(--grid-major);stroke-width:1}
.tk{stroke:var(--grid-major);stroke-width:1}
.tk.on{stroke:var(--recording);stroke-width:1.5}
.tk.next{stroke:var(--recording);stroke-width:1.25;opacity:.4}
/* Paper still feeding: the pen has not stopped, it has not got there yet. */
.feed{stroke:var(--recording);stroke-width:1;opacity:.26;stroke-dasharray:2 7;
  animation:feed 3.4s linear 1.9s infinite}
@keyframes feed{to{stroke-dashoffset:-18}}
.num{font-family:var(--mono);font-size:11px;fill:var(--annotation);text-anchor:middle;
  letter-spacing:.04em}
.num.on{fill:var(--recording)}
.trace-ink{fill:none;stroke:var(--recording);stroke-width:3.5;
  stroke-linecap:round;stroke-linejoin:round;
  stroke-dasharray:var(--len,2400);stroke-dashoffset:var(--len,2400);
  animation:draw 1.7s cubic-bezier(.16,1,.3,1) .15s forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.pen-drop{stroke:var(--recording);stroke-width:1;stroke-dasharray:3 3;opacity:0;
  animation:fade .5s ease-out 1.5s forwards}
.pen-dot{fill:var(--recording);opacity:0;animation:fade .5s ease-out 1.5s forwards}
.pen-halo{fill:none;stroke:var(--recording);stroke-width:1.25;opacity:0;
  animation:halo 2.6s ease-out 1.7s infinite}
@keyframes fade{to{opacity:1}}
@keyframes halo{0%{opacity:.5;r:9}70%{opacity:0;r:24}100%{opacity:0;r:24}}

.pen-note{display:flex;align-items:baseline;gap:10px;margin:0;max-width:40ch;
  color:var(--recording)}
.pen-note .dot{inline-size:7px;block-size:7px;border-radius:50%;
  background:var(--recording);flex:none;translate:0 -2px}

/* ---------- cta ---------- */
.cta{display:inline-flex;align-items:center;gap:12px;
  background:var(--recording);color:#fff;text-decoration:none;
  font-weight:700;font-size:1.03rem;font-stretch:110%;
  padding:17px 30px;min-block-size:52px;
  border:0;transition:background .18s ease,translate .18s ease}
.cta:hover{background:#0B6A3F;translate:0 -1px}
.cta:active{translate:0 0}
.arw{inline-size:20px;block-size:10px;flex:none;fill:none;stroke:currentColor;
  stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;
  transition:translate .2s ease}
a:hover>.arw{translate:3px 0}
.cta .arw{inline-size:22px;block-size:11px;flex:none;fill:none;stroke:currentColor;
  stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;transition:translate .18s ease}
.cta:hover .arw{translate:4px 0}
a:focus-visible,.cta:focus-visible{outline:2.5px solid var(--graphite);outline-offset:3px}

/* ---------- generic blocks ---------- */
.band{border-block:1px solid var(--grid-major)}
.lead-2col{display:grid;gap:clamp(24px,4vw,56px);
  grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);align-items:start}
@media (max-width:820px){.lead-2col{grid-template-columns:1fr}}
.big{font-size:clamp(1.16rem,2vw,1.44rem);line-height:1.5;max-width:44ch}
h2+*{margin-block-start:clamp(18px,2.4vw,26px)}
.sec-head{margin-block-end:clamp(30px,4.4vw,54px)}

/* ---------- channels ---------- */
.channels{width:100%;height:auto;display:block;margin-block:0 clamp(34px,5vw,52px)}
.lane{stroke:var(--grid-major);stroke-width:1}
.chan{fill:none;stroke-width:3;stroke-linecap:round}
.chan.recording{stroke:var(--recording)}
.chan.unrecorded{stroke:var(--unrecorded);stroke-width:1.25;stroke-dasharray:7 6}
.chan.projected{stroke:var(--projected);stroke-width:1.75;stroke-dasharray:1.5 5;
  stroke-linecap:round}
.chan-dot.recording{fill:var(--recording)}
.chan-dot.unrecorded{fill:var(--unrecorded)}
.chan-dot.projected{fill:var(--projected)}
.chan-label{font-family:var(--mono);font-size:12px;letter-spacing:.09em;
  text-anchor:end;fill:var(--graphite)}
@media (max-width:700px){.channels{display:none}}

/* ---------- divisions ---------- */
/* Five channels on one axis. Every lane spans the same twenty-one stations;
   only a division that has reached one carries ink. */
.dchans{width:100%;height:auto;display:block;margin-block:0 clamp(30px,4.4vw,46px)}
.dlane{stroke:var(--grid-major);stroke-width:1}
.dchan{fill:none;stroke:var(--recording);stroke-width:3;stroke-linecap:round}
.dpen{fill:var(--recording)}
.dlabel{font-family:var(--mono);font-size:12px;letter-spacing:.09em;
  text-anchor:end;fill:var(--annotation)}
.dlabel.on{fill:var(--graphite)}
.dstate{font-family:var(--mono);font-size:11px;letter-spacing:.1em;
  text-anchor:end;fill:var(--annotation);text-transform:uppercase}
.dstate.on{fill:var(--recording)}
.dtick{stroke:var(--grid-major);stroke-width:1}
.dnum{font-family:var(--mono);font-size:10.5px;fill:var(--annotation);
  text-anchor:middle;letter-spacing:.04em}
.dnum.axis-cap{text-anchor:end;text-transform:uppercase;letter-spacing:.1em}
@media (max-width:760px){.dchans{display:none}}

.divgrid{display:grid;gap:0;border-block-start:1px solid var(--grid-major)}
.divcard{padding-block:clamp(22px,3vw,30px);
  border-block-end:1px solid var(--grid-major);
  display:grid;grid-template-columns:minmax(0,1.1fr) max-content minmax(0,1.5fr) max-content;
  gap:8px clamp(18px,2.4vw,36px);align-items:start}
@media (max-width:1120px){
  .divcard{grid-template-columns:minmax(0,1fr) max-content minmax(0,1.4fr);row-gap:16px}
  .divmore{grid-column:1/-1}}
@media (max-width:820px){.divcard{grid-template-columns:1fr;gap:14px 0}
  .divmore{grid-column:auto}}
.divstate{color:var(--annotation);grid-column:1/-1;margin:0}
.divcard--recording .divstate{color:var(--recording)}
.divcard h3{margin:0;font-size:clamp(1.16rem,1.75vw,1.38rem);font-stretch:108%}
.divcard h3 a{text-decoration:none;background-image:linear-gradient(var(--grid-major),var(--grid-major));
  background-size:100% 1px;background-repeat:no-repeat;background-position:0 100%}
.divcard h3 a:hover{background-image:linear-gradient(var(--recording),var(--recording))}
.divshare{margin:0}
.divshare .num{font-family:var(--mono);font-size:1.45rem;font-weight:500;
  color:var(--graphite);letter-spacing:-.01em}
.divshare .pc{font-family:var(--mono);font-size:.8rem;color:var(--annotation)}
.divshare .mono{color:var(--annotation);display:block;white-space:nowrap}
.divroles{margin:0;display:grid;grid-template-columns:max-content minmax(0,1fr);
  gap:6px 14px;align-content:start;font-size:.94rem}
.divroles dt{color:var(--annotation);padding-block-start:3px}
.divroles dd{margin:0}
.divroles .dnote{display:block;color:var(--annotation);font-size:.86rem}
.divroles .open{color:var(--annotation);font-style:italic}
.divmore{margin:0;align-self:center;white-space:nowrap}
.divmore a{font-family:var(--mono);font-size:.72rem;letter-spacing:.11em;
  text-transform:uppercase;text-decoration:none;color:var(--recording);
  display:inline-flex;align-items:center;gap:8px}
.divmore a:hover{text-decoration:underline}
@media (max-width:900px){.divmore{align-self:start}}

/* ---------- division page ---------- */
.dpage-head{padding-block:clamp(26px,3.6vw,44px) clamp(30px,4.4vw,52px)}
.crumb{margin:0 0 clamp(14px,2vw,20px);color:var(--annotation)}
.crumb a{color:var(--annotation)}
.dpage-state{margin:0 0 12px;color:var(--annotation)}
.dpage-state.on{color:var(--recording)}
.dstats{display:flex;flex-wrap:wrap;gap:clamp(20px,4vw,64px);margin-block:clamp(22px,3vw,32px) 0;
  padding-block-start:clamp(20px,2.6vw,26px);border-block-start:1px solid var(--grid-major)}
.dstat p{margin:0}
.dstat .v{font-family:var(--mono);font-size:1.6rem;font-weight:500;line-height:1.2}
.dstat .k{color:var(--annotation)}
.people{display:grid;gap:clamp(20px,3vw,28px);
  grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}
.person{padding-block-start:clamp(18px,2.4vw,24px);border-block-start:1px solid var(--grid-major)}
.person .mono{color:var(--annotation)}
.person h3{margin-block:8px 6px}
.person .vacant{color:var(--annotation);font-style:italic}
.person p{font-size:.94rem;margin-block:0 8px}
.dfields{display:grid;gap:0;border-block-start:1px solid var(--grid-major)}
.dfield{display:flex;align-items:baseline;justify-content:space-between;gap:20px;
  padding-block:14px;border-block-end:1px solid var(--grid-minor)}
.dfield span:last-child{font-family:var(--mono);font-size:.86rem;color:var(--annotation);
  flex:none}
.otherdivs{display:flex;flex-wrap:wrap;gap:10px 12px;margin:0;padding:0;list-style:none}
.otherdivs a{font-family:var(--mono);font-size:.72rem;letter-spacing:.11em;
  text-transform:uppercase;text-decoration:none;padding:9px 14px;
  border:1px solid var(--grid-major);display:inline-block}
.otherdivs a:hover{border-color:var(--recording);color:var(--recording)}
.otherdivs .here a{border-color:var(--recording);color:var(--recording)}

.stages{display:grid;gap:clamp(30px,4vw,44px)}
.stage{display:grid;grid-template-columns:244px minmax(0,1fr);
  gap:clamp(22px,3.5vw,48px);align-items:start;
  padding-block-start:clamp(26px,3.4vw,38px);border-block-start:1px solid var(--grid-major)}
.stage:first-child{border-block-start:0;padding-block-start:0}
@media (max-width:720px){.stage{grid-template-columns:150px minmax(0,1fr)}}

.emblem{display:block;inline-size:100%;aspect-ratio:1;margin-block-start:2px;
  -webkit-mask-image:var(--m);mask-image:var(--m);
  -webkit-mask-size:contain;mask-size:contain;
  -webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;
  -webkit-mask-position:center;mask-position:center}
.stage--recording .emblem{background:var(--recording)}
.stage--unrecorded .emblem{background:var(--unrecorded)}
.stage--projected .emblem{background:var(--projected)}
@media (max-width:540px){
  .stage{grid-template-columns:1fr;gap:18px}
  .stage .emblem{inline-size:172px}
}
.stage-state{margin-block:0 10px}
.stage--recording .stage-state{color:var(--recording)}
.stage--unrecorded .stage-state{color:var(--annotation)}
.stage--projected .stage-state{color:var(--projected)}
.stage h3{font-size:clamp(1.35rem,2.6vw,1.85rem);font-stretch:122%;margin-block-end:8px}
.stage--recording h3{color:var(--recording)}
.stage--projected h3{color:var(--projected)}
.expansion{color:var(--annotation);font-size:.94rem;max-width:60ch;margin-block:0 16px;
  overflow-wrap:break-word}
.expansion b{color:var(--graphite);font-weight:700}
.stage-aim{font-weight:700;font-size:1.06rem;margin-block:0 10px;max-width:46ch}
.deliver{font-size:.94rem;color:var(--annotation);line-height:1.6;
  max-width:64ch;margin-block:18px 0;padding-block-start:14px;
  border-block-start:1px solid var(--grid-major)}
.deliver b{display:block;font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;
  text-transform:uppercase;color:var(--annotation);font-weight:400;margin-block-end:7px}
.origin{color:var(--annotation);font-size:.94rem;max-width:60ch;margin-block:14px 0}

/* ---------- roadmap ---------- */
.stns{list-style:none;margin:0;padding:0;position:relative}
/* The list is split at the current station, so each list carries one uniform rail:
   solid green for the recorded run, 1px dashed for what has not been recorded. */
.stns::before{content:"";position:absolute;inset-block-start:18px;
  block-size:calc(var(--draw,1) * (100% - 30px));
  inset-inline-start:47px;inline-size:2px;background:var(--recording)}
.stns-rest::before{inset-inline-start:47.5px;inline-size:1px;
  background:repeating-linear-gradient(to bottom,var(--unrecorded) 0 7px,transparent 7px 13px)}

/* Scroll-drawn state. Only applied by script, and never under reduced motion,
   so the default render is the finished trace. */
.stns.drawing .stn::before{opacity:0;scale:.2 1;transform-origin:left center}
.stns.drawing .stn::after{opacity:0;scale:.4}
.stns.drawing .stn-n,.stns.drawing .stn-t{opacity:.28}
.stns.drawing .stn.is-passed::before{opacity:1;scale:1 1;
  transition:opacity .3s ease,scale .45s cubic-bezier(.16,1,.3,1)}
.stns.drawing .stn.is-passed::after{opacity:1;scale:1;
  transition:opacity .35s ease .1s,scale .5s cubic-bezier(.16,1,.3,1) .1s}
.stns.drawing .stn.is-passed .stn-n,.stns.drawing .stn.is-passed .stn-t{opacity:1;
  transition:opacity .4s ease}
.stn{display:grid;grid-template-columns:38px minmax(0,1fr);column-gap:34px;
  align-items:baseline;padding-block:11px;position:relative}
.stn::before{content:"";position:absolute;inset-inline-start:42px;inset-block-start:1.16em;
  inline-size:12px;block-size:1px;background:var(--unrecorded)}
.stn.done::before{background:var(--recording);block-size:2px;inline-size:14px;
  inset-inline-start:41px}
.stn.here::after{content:"";position:absolute;inset-inline-start:42px;
  inset-block-start:calc(1.16em - 4px);inline-size:10px;block-size:10px;border-radius:50%;
  background:var(--recording);box-shadow:0 0 0 4px var(--paper),0 0 0 5.5px var(--recording)}
.stn-n{font-family:var(--mono);font-size:.7rem;letter-spacing:.02em;
  color:var(--annotation);text-align:end;font-weight:400}
.stn.done .stn-n{color:var(--recording);font-weight:500}
.round-tag{display:block;font-family:var(--mono);font-size:.68rem;letter-spacing:.11em;
  text-transform:uppercase;color:var(--annotation);font-weight:400;margin-block-end:6px}
.stn-t{max-width:62ch;padding-block-start:2px;overflow-wrap:break-word}
.stn.todo .stn-t{color:var(--annotation)}
.here-tag{display:block;font-family:var(--mono);font-size:.6rem;letter-spacing:.11em;
  text-transform:uppercase;color:var(--recording);font-weight:400;margin-block-start:6px}
.notes{display:grid;gap:14px;margin-block:clamp(34px,4.6vw,50px) 0;
  padding-block-start:clamp(22px,3vw,30px);border-block-start:1px solid var(--grid-major)}
.note{display:grid;grid-template-columns:auto minmax(0,1fr);gap:14px;align-items:baseline;
  color:var(--annotation);font-size:.94rem;max-width:74ch}
.note .mono{color:var(--graphite);white-space:nowrap}

.aim-box{border:1.5px solid var(--recording);padding:clamp(22px,3vw,30px);
  margin-block:clamp(30px,4vw,44px) 0;max-width:62ch}
.aim-box p{margin:0;font-size:clamp(1.06rem,1.8vw,1.26rem);line-height:1.45;max-width:none}
.aim-box .mono{color:var(--recording);display:block;margin-block-end:12px}

/* ---------- threshold ---------- */
.thr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));
  gap:clamp(20px,3vw,40px);margin-block:clamp(28px,4vw,42px) 0}
@media (max-width:760px){.thr{grid-template-columns:1fr;gap:0}}
.thr div{padding-block-start:16px;border-block-start:2px solid var(--recording)}
@media (max-width:760px){.thr div{padding-block:16px 20px}}
.thr .mono{color:var(--recording);margin-block-end:8px}
.thr p{margin:0;font-size:.94rem}

.more{margin-block:0}
.more-inline{margin-block-start:14px}
.more-inline > summary{padding-block:12px;border-block-start:1px solid var(--grid-major)}
.deliver-open{border:0;padding-block-start:0;margin-block-start:0}
.more > summary{list-style:none;cursor:pointer;color:var(--annotation);
  padding-block:16px;border-block-start:1px solid var(--grid-major);
  display:flex;align-items:center;gap:10px}
.more > summary::-webkit-details-marker{display:none}
.more > summary::after{content:"";inline-size:6px;block-size:6px;
  border-inline-end:1.5px solid currentColor;border-block-end:1.5px solid currentColor;
  rotate:45deg;translate:0 -2px;transition:rotate .2s ease}
.more[open] > summary::after{rotate:225deg;translate:0 1px}
.more > summary:hover{color:var(--recording)}
.stns-tail{display:none}

/* ---------- rail bar ---------- */
.railbar{position:fixed;inset-block-start:0;inset-inline:0;z-index:40;
  background:var(--paper);border-block-end:1px solid var(--grid-major);
  box-shadow:0 1px 0 rgba(36,40,43,.04),0 8px 24px -18px rgba(36,40,43,.5)}
.railbar[hidden]{display:none}
.railbar-in{display:flex;align-items:center;gap:clamp(10px,2vw,24px);
  padding-block:9px;justify-content:space-between}
.mark-sm{font-size:1.05rem;flex:none}
.rail-sections{flex:1;min-inline-size:0;text-align:start;background:none;border:0;
  font-family:var(--mono);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;
  color:var(--annotation);cursor:pointer;padding:8px 10px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rail-sections::after{content:"";display:inline-block;inline-size:5px;block-size:5px;
  border-inline-end:1.5px solid currentColor;border-block-end:1.5px solid currentColor;
  rotate:45deg;margin-inline-start:9px;translate:0 -2px}
.rail-sections:hover{color:var(--graphite)}
.cta-sm{padding:10px 16px;min-block-size:40px;font-size:.94rem;flex:none}
/* Narrow bar: the menu button and the form button are what the bar is for, so
   the position readout yields first. Below 420px everything tightens again. */
@media (max-width:640px){
  .rail-sections{display:none}
  .cta-sm{padding:10px 13px;font-size:.88rem}
}
@media (max-width:420px){
  .railbar-in{gap:8px}
  .mark-sm{font-size:.95rem}
  .cta-sm{padding:9px 10px;font-size:.8rem}
  .cta-sm .arw{inline-size:16px}
  .rail-burger{inline-size:40px}
}

/* The menu button. Three ruled lines, because the whole page is ruled lines.
   Opens the same menu as the position chip beside it. */
.rail-burger{flex:none;background:none;border:1px solid var(--grid-major);
  cursor:pointer;padding:0;inline-size:44px;block-size:40px;
  display:inline-flex;align-items:center;justify-content:center;gap:0;
  color:var(--graphite)}
.rail-burger:hover{border-color:var(--recording);color:var(--recording)}
.rail-burger .bars{inline-size:19px;block-size:13px;display:block}
.rail-burger .bars line{stroke:currentColor;stroke-width:1.6;stroke-linecap:round;
  transition:transform .22s ease,opacity .16s ease;transform-origin:center}
.rail-burger[aria-expanded="true"] .bars .b1{transform:translateY(5.5px) rotate(45deg)}
.rail-burger[aria-expanded="true"] .bars .b2{opacity:0}
.rail-burger[aria-expanded="true"] .bars .b3{transform:translateY(-5.5px) rotate(-45deg)}
.rail-burger .lbl{position:absolute;inline-size:1px;block-size:1px;overflow:hidden;
  clip-path:inset(50%);white-space:nowrap}
@media (prefers-reduced-motion:reduce){.rail-burger .bars line{transition:none}}

.rail-menu{border-block-start:1px solid var(--grid-major);background:var(--paper);
  padding-block:14px 18px;max-block-size:calc(100dvh - 58px);overflow-y:auto}
.rail-menu[hidden]{display:none}
.rail-menu .wrap{display:grid;gap:18px clamp(24px,5vw,64px);
  grid-template-columns:minmax(0,2fr) minmax(0,1fr)}
@media (max-width:720px){.rail-menu .wrap{grid-template-columns:1fr;gap:14px 0}}
.rail-group>.mono{color:var(--annotation);margin:0 0 6px;
  padding-block-end:6px;border-block-end:1px solid var(--grid-major)}
.rail-links{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr));
  gap:0 20px}
.rail-menu a{font-size:.94rem;text-decoration:none;color:var(--annotation);
  padding:8px 0;display:block}
.rail-menu a:hover{color:var(--recording)}
.rail-menu .rail-div{display:flex;align-items:baseline;justify-content:space-between;gap:14px}
.rail-menu .rail-div .st{font-family:var(--mono);font-size:.62rem;letter-spacing:.1em;
  text-transform:uppercase;flex:none}
.rail-menu .rail-div.on{color:var(--graphite)}
.rail-menu .rail-div.on .st{color:var(--recording)}
.rail-menu a[aria-current="page"]{color:var(--recording)}

/* ---------- who runs this ---------- */
.idcard{display:grid;grid-template-columns:7.2rem minmax(0,1fr);gap:9px 18px;margin:0}
@media (max-width:560px){.idcard{grid-template-columns:1fr;gap:2px 0}
  .idcard dd{margin-block-end:12px}}
.idcard dt{color:var(--annotation);padding-block-start:3px}
.idcard dd{margin:0;font-size:.94rem}
.small-note{color:var(--annotation);font-size:.94rem;margin-block:18px 0;max-width:60ch}
.from-email{color:var(--annotation);font-size:.94rem;margin-block:clamp(22px,3vw,32px) 0 0;
  max-width:58ch;padding-inline-start:14px;border-inline-start:1px solid var(--grid-major)}
.from-email b{color:var(--graphite);font-weight:500}

/* ---------- faq ---------- */
.faq{display:grid;gap:0;margin:0;max-width:74ch}
.faq dt{font-weight:700;font-stretch:96%;font-size:1.075rem;
  padding-block:18px 6px;border-block-start:1px solid var(--grid-major)}
.faq dd{margin:0;color:var(--annotation);font-size:.94rem;padding-block-end:18px;max-width:70ch}

/* ---------- pie ---------- */
.pie-wrap{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);
  gap:clamp(24px,4vw,64px);align-items:center;
  margin-block:0 clamp(44px,6vw,72px)}
@media (max-width:820px){.pie-wrap{grid-template-columns:1fr;gap:8px;justify-items:center}}
.pie{inline-size:100%;max-inline-size:498px;block-size:auto;display:block;overflow:visible}
.slice{stroke:var(--paper);stroke-width:1.75;stroke-linejoin:round;cursor:pointer;
  transition:transform .22s cubic-bezier(.16,1,.3,1),fill .18s ease,filter .18s ease}
.slice.is-active{fill:var(--recording);transform:translate(var(--dx),var(--dy));
  stroke-width:2.25}
.pie.has-active .slice:not(.is-active){filter:saturate(.15) opacity(.6)}

.pie-readout{max-inline-size:26ch}
@media (max-width:820px){.pie-readout{text-align:center;max-inline-size:30ch;
  margin-block-start:20px}}
.pie-hint{color:var(--annotation);margin:0 0 14px}
.pie-name{font-family:var(--sans);font-stretch:120%;font-weight:700;letter-spacing:-.018em;
  font-size:clamp(1.16rem,2.2vw,1.75rem);line-height:1.12;margin:0 0 14px;
  color:var(--recording);text-wrap:balance;min-block-size:5.6em}
.pie-val{font-family:var(--mono);font-weight:500;font-size:clamp(2rem,4.4vw,3.25rem);
  line-height:1;letter-spacing:-.03em;color:var(--graphite);margin:0}
.pie-val .pc{font-size:.42em;letter-spacing:.04em;color:var(--annotation);
  margin-inline-start:.22em}
.pie-rank{color:var(--annotation);margin:14px 0 0}

/* ---------- spectrum ---------- */
.lane-row{display:grid;grid-template-columns:minmax(0,26ch) minmax(0,1fr) 5.4ch;
  gap:clamp(12px,2vw,24px);align-items:center;
  padding-block:9px;border-block-end:1px solid var(--grid-minor)}
.lane-row.peak{border-block-start:1px solid var(--grid-major)}
.lane-row.peak .lane-bar{background:var(--recording);opacity:1}
.lane-row.peak .lane-name,.lane-row.peak .lane-val{color:var(--recording);font-weight:700}
.lane-name{font-size:.94rem;line-height:1.35}
.lane-track{block-size:10px;position:relative;
  background:linear-gradient(var(--grid-minor),var(--grid-minor)) no-repeat;
  background-size:100% 1px;background-position:0 100%}
.lane-track::after{content:"";position:absolute;inset-block:-3px;inset-inline-end:0;
  inline-size:1px;background:var(--grid-major)}
.lane-bar{position:absolute;inset-block:0;inset-inline-start:0;inline-size:var(--w);
  background:var(--unrecorded);opacity:.85}
.lane-val{font-family:var(--mono);font-size:.72rem;text-align:end;color:var(--annotation)}
.lane-val span{opacity:.5}
@media (max-width:640px){
  .lane-row{grid-template-columns:minmax(0,1fr) 5.4ch;row-gap:5px}
  .lane-name{grid-row:1;grid-column:1}
  .lane-val{grid-row:1;grid-column:2}
  .lane-track{grid-row:2;grid-column:1/-1}
}
.caption{color:var(--annotation);font-size:.94rem;margin-block:22px 0;max-width:72ch}

/* ---------- plate ---------- */
.plate{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));
  gap:0 clamp(30px,5vw,72px)}
@media (max-width:760px){.plate{grid-template-columns:1fr}}
.plate div{padding-block:18px;border-block-start:1px solid var(--grid-major)}
.plate h3{margin-block-end:5px}
.plate p{margin:0;color:var(--annotation);font-size:.94rem}
.plate .warn h3{color:var(--graphite)}
.plate .warn{border-block-start-color:var(--graphite);border-block-start-width:2px}

/* ---------- register ---------- */
.register{border-block-start:2px solid var(--recording)}
.reg-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);
  gap:clamp(30px,5vw,72px);align-items:start}
@media (max-width:820px){.reg-grid{grid-template-columns:1fr}}
.honest{list-style:none;margin:0;padding:0;display:grid;gap:13px}
.honest li{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:13px;
  align-items:baseline;font-size:.94rem;color:var(--annotation);max-width:56ch}
@media (max-width:420px){
  .honest li{grid-template-columns:1fr;gap:3px}
}
.honest .k{font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;
  text-transform:uppercase;color:var(--graphite);white-space:nowrap}
.honest b{color:var(--graphite)}
.dest{font-family:var(--mono);font-size:.68rem;letter-spacing:.05em;
  color:var(--annotation);margin-block:18px 0;word-break:break-all;text-transform:none}
.alt{margin-block:26px 0;font-size:.94rem;color:var(--annotation)}
.alt a{text-underline-offset:3px}

/* ---------- close ---------- */
.close{padding-block:clamp(96px,15vw,190px)}
.close blockquote{margin:0;max-width:20ch;
  font-size:clamp(1.9rem,5.4vw,4rem);line-height:1.04;font-weight:800;
  font-stretch:122%;letter-spacing:-.025em;text-wrap:balance}
.close cite{display:block;font-family:var(--mono);font-size:.7rem;letter-spacing:.11em;
  text-transform:uppercase;color:var(--annotation);font-style:normal;
  margin-block-start:clamp(26px,3.6vw,40px)}
.close blockquote::before{content:"";display:block;inline-size:56px;block-size:2px;
  background:var(--recording);margin-block-end:clamp(28px,3.6vw,40px)}

footer{border-block-start:1px solid var(--grid-major);padding-block:40px 56px;
  color:var(--annotation);font-size:.94rem}
footer p{max-width:66ch}
.draft{background:var(--graphite);color:var(--paper);padding-block:9px;max-width:none;
  font-family:var(--mono);font-size:.6rem;letter-spacing:.11em;text-transform:uppercase;
  text-align:center}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;
    transition-duration:.001ms!important}
  .trace-ink{stroke-dashoffset:0}
  .pen-drop,.pen-dot{opacity:1}
  .pen-halo{display:none}
  .feed{animation:none}
  .slice.is-active{transform:none}
}
/* SVG type is in user units, so it shrinks with the box. Scale it back per
   breakpoint instead of cropping the field and moving the pen. */
@media (max-width:1250px){.num,.blank-note{font-size:13px}}
@media (max-width:1100px){.num,.blank-note{font-size:15px}}
@media (max-width:900px){.num,.blank-note{font-size:19px}}
@media (max-width:700px){.num,.blank-note{font-size:12.5px}}
"""

JS = r"""
var CUR = __CUR__;   /* substituted from CURRENT at build time */

// Measure the trace so the draw-on covers exactly its own length.
(function(){
  var p=document.querySelector('.trace-ink');
  if(!p||!p.getTotalLength)return;
  try{var L=Math.ceil(p.getTotalLength());p.style.setProperty('--len',L);}catch(e){}
})();
// Long tails start open, and close only where the screen is short.
(function(){
  if(!window.matchMedia || !matchMedia('(max-width:700px)').matches) return;
  ['moreStations','moreFields'].forEach(function(id){
    var d=document.getElementById(id); if(d) d.open=false; });
})();

// The 21 stations draw as you scroll: the rail extends, each tick lands as it is
// passed. Enhancement only — without this the page renders the finished trace.
(function(){
  if(!('IntersectionObserver' in window)) return;
  if(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var lists=[].slice.call(document.querySelectorAll('.stns:not(.stns-tail)'));
  if(!lists.length) return;
  lists.forEach(function(l){ l.classList.add('drawing'); l.style.setProperty('--draw','0'); });

  var ticking=false;
  function frame(){
    ticking=false;
    var vh=window.innerHeight;
    lists.forEach(function(list){
      var r=list.getBoundingClientRect();
      // the pen sits two-thirds down the viewport; progress is how far the list
      // has travelled past it
      var line=vh*0.66;
      var p=(line-r.top)/Math.max(r.height,1);
      p=Math.max(0,Math.min(1,p));
      list.style.setProperty('--draw',p.toFixed(3));
      var y=r.top+r.height*p;
      [].forEach.call(list.querySelectorAll('.stn'),function(li){
        var t=li.getBoundingClientRect().top+14;
        li.classList.toggle('is-passed', t<=y+2);
      });
      if(p>=1) { list.classList.remove('drawing'); list.style.removeProperty('--draw'); }
    });
  }
  function onScroll(){ if(!ticking){ ticking=true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll',onScroll,{passive:true});
  window.addEventListener('resize',onScroll);
  // a closed <details> changes the list height, so redraw when it opens
  [].forEach.call(document.querySelectorAll('.more'),function(d){
    d.addEventListener('toggle',onScroll); });
  frame();
})();

// Sticky bar: appears past the first screen, tracks where you are, and opens the
// menu from either control. On a division page the label is fixed to that
// division and its station, so scrolling does not overwrite it.
(function(){
  var bar=document.getElementById('railbar'); if(!bar) return;
  var head=document.querySelector('.hero') || document.querySelector('.dpage-head');
  if(!head) return;
  var where=document.getElementById('railWhere'),
      menu=document.getElementById('railMenu'),
      tog=document.getElementById('railToggle'),
      burg=document.getElementById('railBurger'),
      fixed=bar.hasAttribute('data-fixed'),
      ctrls=[tog,burg].filter(Boolean);
  var secs=[].slice.call(document.querySelectorAll('main section[id]'));

  function setOpen(open){
    menu.hidden=!open;
    ctrls.forEach(function(c){ c.setAttribute('aria-expanded',String(open)); });
  }
  function close(){ setOpen(false); }
  ctrls.forEach(function(c){
    c.addEventListener('click',function(){ setOpen(menu.hidden); });
  });
  menu.addEventListener('click',function(e){ if(e.target.closest('a')) close(); });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape' && !menu.hidden){ close(); (burg||tog).focus(); } });
  // a click outside the bar closes it
  document.addEventListener('click',function(e){
    if(!menu.hidden && !bar.contains(e.target)) close(); });

  function onScroll(){
    var past=window.scrollY > head.offsetTop+head.offsetHeight-80;
    if(past===bar.hidden){ bar.hidden=!past; if(!past) close(); }
    if(!past || fixed) return;
    var y=window.scrollY+140, cur=null;
    for(var i=0;i<secs.length;i++){ if(secs[i].offsetTop<=y) cur=secs[i]; }
    if(cur){ var h=cur.querySelector('h2');
      where.textContent = h ? h.textContent : 'Station ' + CUR + ' \u00B7 now'; }
  }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
})();

// Pie readout: name, share and rank follow the pointer, tap or arrow keys.
(function(){
  var pie=document.querySelector('.pie'); if(!pie) return;
  var slices=[].slice.call(pie.querySelectorAll('.slice'));
  var name=document.getElementById('ro-name'), pct=document.getElementById('ro-pct'),
      rank=document.getElementById('ro-rank');
  function activate(el){
    if(!el) return;
    slices.forEach(function(s){ s.classList.toggle('is-active', s===el); });
    pie.classList.add('has-active');
    name.textContent=el.dataset.name;
    pct.textContent=el.dataset.pct;
    var i=+el.dataset.rank;
    rank.textContent=(i===1?'Largest field \u00B7 ':'')+'rank '+i+' of '+slices.length;
  }
  pie.addEventListener('pointerover',function(e){
    var t=e.target.closest('.slice'); if(t) activate(t);});
  pie.addEventListener('click',function(e){
    var t=e.target.closest('.slice'); if(t) activate(t);});
  // arrow keys step through slices once the figure has focus
  pie.setAttribute('tabindex','0');
  pie.addEventListener('keydown',function(e){
    var i=slices.findIndex(function(s){return s.classList.contains('is-active');});
    if(e.key==='ArrowRight'||e.key==='ArrowDown'){activate(slices[(i+1)%slices.length]);e.preventDefault();}
    if(e.key==='ArrowLeft'||e.key==='ArrowUp'){activate(slices[(i-1+slices.length)%slices.length]);e.preventDefault();}
  });
  activate(slices[0]);
})();
"""

CONTRACT = """<!--
THESIS: Iran-LIFT is a live instrument readout, not a diaspora-NGO landing page; one ink
trace crosses 21 stations and stops at station CURRENT, where the project actually is. It refuses
the warm hero + three icon cards + testimonial band this category always ships.
OWN-WORLD: ruled chart paper (#FBFAF8 ground, sage 8/40px grid), plotter inks - recording
green #0E7C4A solid, unrecorded graphite #8A9196 dashed, projected red #D2242B dotted;
Archivo / Archivo Expanded with Martian Mono for stations, keywords and values.
STORY: a cautious Iranian scientist sees the machinery, believes it is a real research
operation and not a government front, and clicks through to the anonymous form.
FIRST VIEWPORT: full-bleed grid; headline top-left; the horizontal trace beneath it stopping
dead at the current station with the pen and a live halo; the action follows beneath it.
FORM: Chart Recorder, candidate 6 of 7 on the grounded list, seed key 4b07f79d.
FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review,
the verdict, and DESIGN.md
-->"""


SECTIONS = [("what", "What this is"), ("who", "Who runs this"),
            ("divisions", "The five divisions"), ("stages", "Three stages"),
            ("stations", "The 21 stations"), ("wait", "Why it takes months"),
            ("fields", "Who has registered"), ("run", "How it is run"),
            ("questions", "Questions"), ("register", "Register")]

BURGER = ('<svg class="bars" viewBox="0 0 19 13" aria-hidden="true" focusable="false">'
          '<line class="b1" x1="1" y1="1" x2="18" y2="1"/>'
          '<line class="b2" x1="1" y1="6.5" x2="18" y2="6.5"/>'
          '<line class="b3" x1="1" y1="12" x2="18" y2="12"/></svg>')


def railbar(where, home, dirp, here_key=None):
    """The sticky bar, shared by every page.

    home  path prefix back to the home page: "" on index, "../" on a division page
    dirp  path prefix to the division pages: "divisions/" on index, "" inside it

    Two controls open one menu: the position chip, which also says where you are,
    and the menu button beside it. Both stay in sync."""
    secs = "".join(f'<a href="{home}#{sid}">{label}</a>' for sid, label in SECTIONS)
    divs = []
    for d in DIVISIONS:
        st = f'Station {d["station"]}' if d["station"] else "Forming"
        cur = ' aria-current="page"' if here_key == d["key"] else ""
        on = " on" if d["station"] else ""
        divs.append(f'<a class="rail-div{on}" href="{dirp}{d["key"]}.html"{cur}>'
                    f'<span>{d["short"]}</span><span class="st">{st}</span></a>')
    fixed = ' data-fixed="1"' if here_key else ''
    return f'''<div class="railbar" id="railbar" hidden{fixed}>
  <div class="wrap railbar-in">
    <a class="mark mark-sm" href="{home or './'}"><span class="ir">Iran</span><span
      class="l">L</span><span class="i">I</span><span class="f">F</span><span class="t">T</span></a>
    <button class="rail-sections mono" id="railToggle" aria-expanded="false"
            aria-controls="railMenu">
      <span id="railWhere">{where}</span>
    </button>
    <button class="rail-burger" id="railBurger" aria-expanded="false" aria-controls="railMenu">
      {BURGER}<span class="lbl">Menu</span>
    </button>
    <a class="cta cta-sm" href="{FORM}" target="_blank" rel="noopener noreferrer">{CTA_LABEL} {ARROW}</a>
  </div>
  <nav class="rail-menu" id="railMenu" hidden aria-label="Site">
    <div class="wrap">
      <div class="rail-group">
        <p class="mono">On the home page</p>
        <div class="rail-links">{secs}</div>
      </div>
      <div class="rail-group">
        <p class="mono">Divisions</p>
        <div>{''.join(divs)}</div>
      </div>
    </div>
  </nav>
</div>'''


def person_block(p, role_label):
    """One leadership slot. Filled or vacant, the slot is always drawn — that is
    how each division shows it carries its own people."""
    if not p:
        return f'''<div class="person">
        <p class="mono">{role_label}</p>
        <h3 class="vacant">To be appointed</h3>
        <p>This division names its own {role_label.lower()}. Researchers working in these
        fields who are willing to take the role can say so when they register.</p>
      </div>'''
    verify = (f'<p><a href="{p["verify"]}" target="_blank" rel="noopener noreferrer">'
              f'{p["verify_label"]}</a></p>') if p.get("verify") else ""
    email = (f'<p><a href="mailto:{p["email"]}">{p["email"]}</a></p>') if p.get("email") else ""
    note = f'<p class="mono">{p["note"]}</p>' if p.get("note") else ""
    return f'''<div class="person">
        <p class="mono">{role_label}</p>
        <h3>{p["name"]}</h3>
        {note}
        <p>{p["detail"]}</p>
        {verify}{email}
      </div>'''


def division_page(d, draft_banner):
    """One division page, from the same template for all five."""
    robots = "noindex,nofollow" if DRAFT else "index,follow"
    st = div_status(d)
    fl = div_fields(d)
    plain = d["name"].replace("&amp;", "and")

    state = (f'Station {d["station"]} &middot; recording'
             if d["station"] else "Forming &middot; not yet recording")
    bar_where = (f'{d["short"]} &middot; Station {d["station"]}'
                 if d["station"] else f'{d["short"]} &middot; Forming')
    station_stat = (f'<p class="v">{d["station"]}</p><p class="k mono">of 21 stations</p>'
                    if d["station"] else
                    '<p class="v">&mdash;</p><p class="k mono">no station yet</p>')

    fields_html = "\n".join(
        f'<div class="dfield"><span>{name}</span><span>{pct:.1f}%</span></div>'
        for name, pct in fl)

    HERE_CLS = ' class="here"'
    others = "\n".join(
        f'<li{HERE_CLS if o["key"] == d["key"] else ""}>'
        f'<a href="{o["key"]}.html">{o["short"]}</a></li>' for o in DIVISIONS)

    if d["station"]:
        run = (f'''<p class="big">This division is at station {word(d["station"])} of the
      twenty-one that make up Stage&nbsp;1. Its teams are being formed now.</p>
      <p>Stations one to {word(CURRENT)} are run by the co-founders. From station
      {word(CURRENT + 1)} onward each team runs itself: it chooses its own question, assigns its
      own tasks, and decides authorship by contribution. The division lead supports that work,
      and does not do it for them.</p>''')
    else:
        run = (f'''<p class="big">This division has not started recording. Its fields are still
      gathering keywords, and no team has reached the size needed to form.</p>
      <p>A team forms when three to ten people share a keyword cluster, at least one of them is
      willing to lead, and at least three hold a current academic affiliation. When these fields
      reach that point, this division names its own lead and begins its own run through the
      twenty-one stations &mdash; on its own timing, not anyone else&rsquo;s.</p>''')

    contact = ""
    if d["lead"] and d["lead"].get("email"):
        contact = f'''<p class="big">Questions about {plain} go to this division.</p>
      <p><a href="mailto:{d["lead"]["email"]}">{d["lead"]["email"]}</a> &mdash;
      {d["lead"]["name"]}, division lead.</p>
      <p class="small-note">Work in a different field? Each division answers its own
      correspondence. Pick the one your work falls in from the list below.</p>'''
    else:
        contact = '''<p class="big">This division has not yet named a lead, so it has no
      contact address of its own.</p>
      <p class="small-note">If your work is in these fields, register and say that you are
      willing to lead. The role belongs to someone working in this division, not to another
      one.</p>'''

    note = f'<p class="caption">{d["note"]}</p>' if d.get("note") else ""

    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{plain} &mdash; Iran-LIFT</title>
<meta name="description" content="The {plain} division of Iran-LIFT: {div_share(d):.1f}% of the
registry across {len(fl)} STEM fields, with its own lead and its own position on the twenty-one
stations of Stage 1.">
<meta name="robots" content="{robots}">
<meta name="referrer" content="no-referrer">
<link rel="stylesheet" href="../site.css">
</head>
<body>
{CONTRACT}

{draft_banner}

{railbar(bar_where, "../", "", here_key=d["key"])}

<header class="masthead" id="top">
  <div class="wrap">
    <a class="mark" href="../"><span class="ir">Iran</span><span class="l">L</span><span
      class="i">I</span><span class="f">F</span><span class="t">T</span></a>
  </div>
</header>

<main>
<section class="dpage-head">
  <div class="wrap">
    <p class="crumb mono"><a href="../">Iran-LIFT</a> &middot;
      <a href="../#divisions">Divisions</a></p>
    <p class="dpage-state mono{' on' if d['station'] else ''}">{state}</p>
    <h1>{d['name']}</h1>
    <p class="lede">{d['blurb']}</p>
    <div class="dstats">
      <div class="dstat"><p class="v">{div_share(d):.1f}%</p>
        <p class="k mono">of the registry</p></div>
      <div class="dstat"><p class="v">{len(fl)}</p><p class="k mono">STEM fields</p></div>
      <div class="dstat">{station_stat}</div>
    </div>
  </div>
</section>

<hr class="rule">

<section class="band">
  <div class="wrap">
    <div class="sec-head"><h2>Who runs this division</h2></div>
    <div class="people">
      {person_block(d["lead"], "Division lead")}
      {person_block(d["info"], "Information manager")}
    </div>
    <p class="small-note">Members are never listed. The registry publishes no names, no
    institutions and no totals, and it never has &mdash; only the people who have taken a
    published role appear here.</p>
  </div>
</section>

<hr class="rule">

<section>
  <div class="wrap lead-2col">
    <h2>How this division works</h2>
    <div>{run}
      <p class="small-note"><a href="../#stations">See all twenty-one stations {ARROW}</a></p>
    </div>
  </div>
</section>

<hr class="rule">

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Fields in this division</h2>
      <p class="big">These are the options on the registration form that belong here, with
      each field&rsquo;s share of the whole registry as of {SNAPSHOT}.</p>
    </div>
    <div class="dfields">
      {fields_html}
    </div>
    <p class="caption">Together, {div_share(d):.1f}% of everyone registered so far. Shares are a
    moving snapshot, not a final figure.</p>
    {note}
  </div>
</section>

<hr class="rule">

<section>
  <div class="wrap lead-2col">
    <h2>Contact</h2>
    <div>{contact}</div>
  </div>
</section>

<hr class="rule">

<section class="band">
  <div class="wrap">
    <div class="sec-head"><h2>The other divisions</h2></div>
    <ul class="otherdivs">
      {others}
    </ul>
  </div>
</section>

<section class="register">
  <div class="wrap">
    <div class="sec-head"><h2>Register</h2></div>
    <p class="big">Enter your field and five to seven keywords. Anonymous, free, no account.
    When enough people share your keywords, a team forms.</p>
    <p style="margin-block:clamp(26px,3.4vw,34px) 0">
      <a class="cta" href="{FORM}" target="_blank" rel="noopener noreferrer">
        {CTA_LABEL} {ARROW}</a></p>
    <p class="dest">{FORM.replace('https://', '')}</p>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p><b>Iran-LIFT</b>. Link Iranian scientists worldwide (GoNDISHAPUR); Ignite output
    and funding (Sci-MORGH); Form Top-tier hubs in Iran (AVICENNA).</p>
    <p style="margin-block-start:14px">A non-profit, community-benefit initiative. Not affiliated
    with any government or state programme. Each division is run separately and answers its own
    correspondence &mdash; <a href="../#divisions">see all five</a>.</p>
  </div>
</footer>

<script src="../site.js"></script>
</body>
</html>
'''


def build():
    _check_divisions()
    robots = "noindex,nofollow" if DRAFT else "index,follow"
    email_line = ('<p class="from-email">If you received our invitation email, sent '
                  f'{INVITE_DATE} from <b>ehsan.pashayahi@helsinki.fi</b>, this is the same '
                  'project.</p>') if SHOW_EMAIL_LINE else ''
    draft_banner = ('<p class="draft">Draft: prepared for review by the Iran-LIFT '
                    'co-founders. Not yet an official page.</p>') if DRAFT else ''

    stages_html = "\n".join(f'''<article class="stage stage--{s['state']}">
      <span class="emblem" role="img" aria-label="{s['label']} emblem"
           style="--m:url({data_url('assets/' + s['icon'])})"></span>
      <div>
        <p class="mono stage-state">Stage {s['n']} &middot; {s['state_label']}</p>
        <h3>{s['label']}</h3>
        <p class="expansion">{s['expansion']}</p>
        <p class="stage-aim">{s['aim']}</p>
        <p>{s['body']}</p>
        <p class="origin">{s['src']}</p>
        {'<p class="deliver"><b>Deliverables</b>' + s['deliver'] + '</p>' if s['state'] == 'recording' else '<details class="more more-inline"><summary class="mono">Deliverables</summary><p class="deliver deliver-open">' + s['deliver'] + '</p></details>'}
      </div>
    </article>''' for s in STAGES)

    plate_html = "\n".join(
        f'''<div{' class="warn"' if i == 1 else ''}><h3>{t}</h3><p>{d}</p></div>'''
        for i, (t, d) in enumerate(PRINCIPLES))

    # One stylesheet and one script, shared by the home page and every division
    # page. Same-origin, so the promise that the site makes no third-party
    # request still holds.
    (HERE / "site.css").write_text(CSS, encoding="utf-8")
    js = JS.replace("__CUR__", str(CURRENT))
    if "__CUR__" in js:
        raise SystemExit("CURRENT was not substituted into the script")
    (HERE / "site.js").write_text(js, encoding="utf-8")

    doc = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Iran-LIFT &mdash; Stage 1: GoNDISHAPUR</title>
<meta name="description" content="A diaspora-led, non-profit network connecting Iranian STEM
researchers worldwide into small collaboration pods that publish together. Stage 1 is running.
Registration is anonymous and free.">
<meta name="robots" content="{robots}">
<meta name="referrer" content="no-referrer">
<link rel="stylesheet" href="site.css">
</head>
<body>
{CONTRACT}

{draft_banner}

{railbar(f"Station {CURRENT} &middot; now", "", "divisions/")}

<header class="masthead" id="top">
  <div class="wrap">
    <a class="mark" href="./"><span class="ir">Iran</span><span class="l">L</span><span class="i">I</span><span class="f">F</span><span class="t">T</span></a>
  </div>
</header>

<main>
<section class="hero">
  <div class="wrap">
    <h1>Iranian scientists, scattered. One trace, twenty-one stations.</h1>
    <p class="lede">Iran-LIFT matches Iranian researchers across the world by their own research
    keywords, gathers them into small teams, and those teams publish. Stage&nbsp;1 is running now.</p>
    <ul class="facts mono" role="list">
      <li>Non-profit</li><li>Anonymous</li><li>No fees, ever</li><li>Diaspora-led</li>
    </ul>

    <div class="readout">
      {hero_trace()}
    </div>

    <div class="readout-foot">
      <p class="pen-note"><span class="dot"></span>
        <span><span class="mono">Station {CURRENT} &middot; now</span><br>
        {current_step_text()}.</span></p>
      <div class="readout-act">
        <a class="cta" href="{FORM}" target="_blank" rel="noopener noreferrer">
          {CTA_LABEL} {ARROW}</a>
        <p class="cta-dest mono">Anonymous Google&nbsp;Form &middot; no name, no account</p>
      </div>
    </div>

    {email_line}
  </div>
</section>

<hr class="rule">

<section class="band" id="what">
  <div class="wrap lead-2col">
    <h2>What this is</h2>
    <div>
      <p class="big">A non-profit network, started by Iranian researchers in Nordic and North
      American universities, that turns a scattered diaspora into working research teams.</p>
      <p>You enter the STEM topics you work in and five to seven keywords describing your
      expertise. Nothing else. When enough people share a keyword, a small team forms around it,
      chooses its own question, writes it up, and submits it. Authorship follows contribution.
      Everyone approves the draft before it goes out.</p>
      <p><b>Iran-LIFT is not governmental and not political.</b> It is run by researchers in the diaspora.
      Nobody is asked for their politics, and nobody is asked for their name.</p>
    </div>
  </div>
</section>

<hr class="rule">

<section class="band" id="who">
  <div class="wrap lead-2col">
    <h2>Who runs this</h2>
    <div>
      <p class="big">Iran-LIFT was started by Iranian researchers working in Nordic and North
      American universities. The work is split into five divisions, and each division is run by
      the people who work in it.</p>
      <p>One co-founder has made his role public, and you can check him yourself. He leads the
      Life&nbsp;&amp; Health Sciences division, and the questions he answers are the ones inside
      it.</p>
      <dl class="idcard">
        <dt class="mono">Name</dt><dd><b>Dr. Ehsan Pashay Ahi</b></dd>
        <dt class="mono">Role</dt><dd>Co-founder, Iran-LIFT &middot; Division lead,
          <a href="divisions/life-health.html">Life&nbsp;&amp; Health Sciences</a></dd>
        <dt class="mono">Position</dt><dd>Postdoctoral researcher, Institute of Biomedicine,
          University of Turku, Finland. Previously University of Helsinki.</dd>
        <dt class="mono">Verify</dt><dd><a href="https://orcid.org/0000-0002-6528-1187"
          target="_blank" rel="noopener noreferrer">orcid.org/0000-0002-6528-1187</a> &mdash;
          his public research record, which lists Iran-LIFT under Service. Around 1,400
          citations, h-index 23, including work in PNAS.</dd>
      </dl>
      <p class="small-note">Other co-founders exist but have not made their names public. That
      is deliberate: the same safety reasoning that lets you register anonymously applies to
      the people organising it. Each division publishes its own leads as they take the role.</p>
    </div>
  </div>
</section>

<hr class="rule">

<section id="divisions">
  <div class="wrap">
    <div class="sec-head">
      <h2>Five divisions, one axis</h2>
      <p class="big">The twenty STEM fields on the registration form are grouped into five
      divisions. Each has its own lead, its own members and its own position on the
      twenty-one stations.</p>
    </div>
    {division_channels()}
    <div class="divgrid">
      {division_cards()}
    </div>
    <p class="caption">A division starts recording when its fields reach team size, which
    happens at different times for each. Life&nbsp;&amp; Health Sciences holds
    {div_share(DIVISIONS[0]):.1f}% of the registry and reached station {CURRENT} first. The rest
    are still gathering keywords, and take the role of lead as researchers in those fields step
    forward.</p>
  </div>
</section>

<hr class="rule">

<section id="stages">
  <div class="wrap">
    <div class="sec-head">
      <h2>Three stages, one axis</h2>
      <p class="big">Stage&nbsp;1 is being recorded now. Stage&nbsp;2 has not started.
      Stage&nbsp;3 is projected.</p>
    </div>
    {stage_channels()}
    <div class="stages">
      {stages_html}
    </div>
  </div>
</section>

<hr class="rule">

<section class="band" id="stations">
  <div class="wrap">
    <div class="sec-head">
      <h2>The twenty-one stations</h2>
      <p class="big">The whole of Stage&nbsp;1, start to finish. The co-founders run stations
      one to {word(CURRENT)}; from station {word(CURRENT+1)} the teams run themselves.</p>
    </div>
    <ol class="stns" role="list">
      {roadmap()}
    </ol>

    <div class="aim-box">
      <span class="mono">The aim of stage 1</span>
      <p>Every participant finishes with at least <b>one first-author paper</b> and
      <b>one co-author paper</b>.</p>
    </div>

    <div class="notes">
      <p class="note"><span class="mono">Stations 1&ndash;{CURRENT}</span>
        <span>Run by the co-founders of Iran-LIFT.</span></p>
      <p class="note"><span class="mono">Stations {CURRENT+1}+</span>
        <span>Run by the leaders of each formed team, with help from the co-founders when
        it is needed.</span></p>
      <p class="note"><span class="mono">Copyright</span>
        <span>Protection is already in place for topics with generated text and materials, and
        begins again as soon as any new material is produced.</span></p>
    </div>
  </div>
</section>

<hr class="rule">

<section id="wait">
  <div class="wrap">
    <div class="sec-head">
      <h2>Why it takes months</h2>
      <p class="big">A team cannot form until enough people share a keyword. Until then, your
      entry sits in the pool and nothing visible happens. This is how the matching works, and it is
      not a sign you have been forgotten.</p>
    </div>
    <div class="thr">
      <div><p class="mono">3 to 10 people</p><p>sharing one keyword cluster</p></div>
      <div><p class="mono">At least 1 leader</p><p>willing to coordinate the team</p></div>
      <div><p class="mono">At least 3 affiliated</p><p>with a current academic institution</p></div>
    </div>
    <p class="caption">When your cluster reaches this threshold, you are contacted, but
    only if you chose to be. If you asked to stay anonymous, you stay anonymous.</p>
  </div>
</section>

<hr class="rule">

<section class="band" id="fields">
  <div class="wrap">
    <div class="sec-head">
      <h2>Who has registered so far</h2>
      <p class="big">Only the fields people work in. The registry publishes no names, no
      institutions and no totals, and it never has.</p>
    </div>
    <div class="pie-wrap">
      {pie()}
      <div class="pie-readout" id="readout">
        <p class="mono pie-hint">Tap or hover a slice</p>
        <p class="pie-name" id="ro-name">Biology / Biomedical Sciences / Bioinformatics / Genetics</p>
        <p class="pie-val"><span id="ro-pct">16.5</span><span class="pc">%</span></p>
        <p class="mono pie-rank" id="ro-rank">Largest field &middot; rank 1 of 20</p>
      </div>
    </div>

    {spectrum()}
    <p class="caption">Relative share of participants by field. Bars are scaled to the largest
    field, not to 100%; the values sum to 100.1% after rounding. This is a moving snapshot, not
    a final figure. Life-science fields dominate, which is why researchers in biology,
    biomedicine, bioinformatics, genetics and omics are asked to register early &mdash; those
    topics reach team size first. Every field above belongs to one of
    <a href="#divisions">the five divisions</a>, each run by its own lead.</p>
  </div>
</section>

<hr class="rule">

<section id="run">
  <div class="wrap">
    <div class="sec-head">
      <h2>How it is run</h2>
      <p class="big">The commitments the project made to itself before it asked anyone
      to join.</p>
    </div>
    <div class="plate">
      {plate_html}
    </div>
  </div>
</section>

<hr class="rule">

<section class="band" id="questions">
  <div class="wrap">
    <div class="sec-head"><h2>Questions people ask</h2></div>
    <dl class="faq">
      <dt>How do I check this is real?</dt>
      <dd>Open the ORCID record linked above. It is a public research profile that lists
        Iran-LIFT, and it is not something an outsider can edit. The registration form names the same person.</dd>
      <dt>What happens after I submit?</dt>
      <dd>Nothing visible, for a while. Your keywords go into a pool. When enough people share
        a keyword, a team forms and you are contacted &mdash; but only if you chose to be
        contacted. This can take several months.</dd>
      <dt>Can I change my mind or withdraw?</dt>
      <dd>Yes. Write to the lead of <a href="#divisions">the division your work falls in</a> and
        ask for your entry to be removed. If you registered without giving any contact details,
        there is nothing tying the entry to you in the first place.</dd>
      <dt>Why do you not publish how many people have registered?</dt>
      <dd>Because a total is a fact about a group of people, and this project publishes no
        facts about people. The share by field is the most that can be shown without saying
        anything about who is taking part.</dd>
      <dt>Is this connected to any government?</dt>
      <dd>No. Iran-LIFT is diaspora-led and non-profit, has no state affiliation and takes no
        government funding. It is separate from any official programme that connects Iranians
        abroad with institutions inside Iran.</dd>
      <dt>I am not Iranian. Can I help?</dt>
      <dd>Yes. Non-Iranian colleagues are welcome as contributors on teams, and as mentors.
        Write to the lead of <a href="#divisions">the division closest to your work</a>.</dd>

      <dt>Who do I write to?</dt>
      <dd>The lead of the division your field belongs to. Each of
        <a href="#divisions">the five divisions</a> lists its own lead and its own contact, and
        handles its own teams. A division that has not yet named a lead says so.</dd>
    </dl>
  </div>
</section>

<hr class="rule">

<section class="register" id="register">
  <div class="wrap">
    <div class="sec-head"><h2>The pen is at station {CURRENT}.</h2></div>
    <div class="reg-grid">
      <div>
        <p class="big">Enter your field and your keywords. When enough people share them,
        a team forms and the work starts.</p>
        <p style="margin-block:clamp(26px,3.4vw,34px) 0">
          <a class="cta" href="{FORM}" target="_blank" rel="noopener noreferrer">
            {CTA_LABEL} {ARROW}</a></p>
        <p class="dest">{FORM.replace('https://', '')}</p>
        <p class="small-note" style="margin-block-start:12px">The form is hosted by Google,
        which is not reachable from every network. If it does not open, try another connection,
        or write to your division lead and register by email instead.</p>
        <p class="alt">Not Iranian, but want to support the research or mentor?
          <a href="#divisions">Write to the lead of the relevant division.</a></p>
      </div>
      <ul class="honest" role="list">
        <li><span class="k">Identity</span><span>No name, no affiliation, no account.
          You may register under an alias you have never used anywhere else.</span></li>
        <li><span class="k">Cost</span><span><b>Free, always.</b> Anyone charging a fee on
          behalf of Iran-LIFT is unauthorised. Report it.</span></li>
        <li><span class="k">Time</span><span>Matching can take <b>several months</b>. You will
          hear nothing until your keyword cluster reaches team size.</span></li>
        <li><span class="k">Contact</span><span>Only shared if you opt in, and visible only to
          the lead of the division your field belongs to.</span></li>
        <li><span class="k">Governance</span><span><b>Diaspora-led and non-profit.</b>
          Not governmental, not political, no state affiliation, no funding from any
          government.</span></li>
        <li><span class="k">This site</span><span>Collects nothing. No cookies, no analytics,
          no third-party requests. Its only outbound links are the form, the ORCID record above and the
          contact address.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="close">
  <div class="wrap">
    <blockquote>Iran&rsquo;s future will be written by those who show up &mdash; together.</blockquote>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p><b>Iran-LIFT</b>. Link Iranian scientists worldwide (GoNDISHAPUR); Ignite output
    and funding (Sci-MORGH); Form Top-tier hubs in Iran (AVICENNA).</p>
    <p style="margin-block-start:14px">A non-profit, community-benefit initiative. Not affiliated
    with any government or state programme. Each division is run separately and answers its own
    correspondence &mdash; <a href="#divisions">find the division your work falls in</a>.</p>
  </div>
</footer>

<script src="site.js"></script>
</body>
</html>
'''
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT}  ({len(doc)//1024} KB)")

    dd = HERE / "divisions"
    dd.mkdir(exist_ok=True)
    for d in DIVISIONS:
        page = division_page(d, draft_banner)
        (dd / f"{d['key']}.html").write_text(page, encoding="utf-8")
        print(f"wrote {dd / (d['key'] + '.html')}  ({len(page)//1024} KB)")
    print(f"wrote {HERE / 'site.css'}  ({len(CSS)//1024} KB)")
    print(f"wrote {HERE / 'site.js'}   ({len(js)//1024} KB)")


if __name__ == "__main__":
    build()
