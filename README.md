# Iran-LIFT

A static site for **Iran-LIFT**, a non-profit, diaspora-led network that matches Iranian STEM
researchers worldwide by their own research keywords, gathers them into small teams, and
publishes together. Stage 1 is **GoNDISHAPUR**.

> **Status: draft.** This page is prepared for review by the Iran-LIFT co-founders and is not
> yet official. It ships with a visible draft banner and `noindex,nofollow`. See
> *Publishing* below for the one line that changes both.

---

## What this is

One page, no build tooling, no dependencies, no JavaScript framework. Open `index.html` in a
browser and it works. Upload this folder to GitHub Pages and it works there too.

The site makes **zero third-party requests**. Fonts are self-hosted and subset. There is no
analytics, no cookies, no storage, and no form of its own. Its only outbound links are the
registration form, an ORCID record, and a contact address. That is a deliberate property, not
an oversight — the project's own stated policy is to keep its public surface small.

## Files

```
index.html    the home page
divisions/    one page per division, generated from the same template
site.css      the stylesheet, shared by every page
site.js       the script, shared by every page
build.py      the generator — EDIT THIS, not the HTML
assets/       three stage emblems, stored as alpha masks and coloured by CSS
              (generated — see Emblems below, do not hand-edit)
fonts/        Archivo and Martian Mono, subset to the characters used
.nojekyll     stops GitHub Pages running Jekyll over the files
```

All HTML, `site.css` and `site.js` are generated. Any hand-edit is lost the next time anyone
runs the build.

## Navigation

Every page carries the same sticky bar, which appears once you scroll past the first screen:

```
[Iran LIFT]   [where you are]   [☰]   [Add your keywords →]
```

The position readout and the ☰ button open the same menu — the ten home-page sections on one
side, the five divisions on the other, each with its station or *forming* status. On a division
page the readout is fixed to that division (`Computing · Forming`) instead of tracking scroll,
and the division you are on is marked `aria-current="page"`.

Below 640px the position readout is hidden so the menu and form buttons always fit; the menu
itself is unchanged. Menu contents come from `SECTIONS` and `DIVISIONS` — adding a division
adds it to the menu on every page automatically.

## Divisions

The twenty STEM fields on the registration form are grouped into five divisions, each with its
own lead, its own information manager and its own position on the twenty-one stations. All five
render from one template, so a division with no lead yet shows the same slots as one that has
them, marked *to be appointed*.

`DIVISIONS` near the top of `build.py` is the only place this is defined. To stand a division up,
fill in its `lead`, `info` and `station`; to add one, append a dict in the same shape. The build
refuses to run if any field belongs to no division or to two, or if the division shares stop
matching the field totals — a wrong number fails the build instead of getting published.

`station` is `None` for every division that has not started recording, and it should stay that
way until someone knows the real number. Nothing on the site guesses it.

## Editing

Install nothing. Python 3 only.

```bash
python3 build.py
```

Five things at the top of `build.py` control everything that changes over time:

| Variable | What it drives |
|---|---|
| `CURRENT` | The station the project is on. Updates the hero trace, the pen, the rail length, where the station list collapses, and eight sentences of copy. |
| `FIELDS` | The field percentages. Redraws both the pie and the ranked bars. |
| `SNAPSHOT` | The date those percentages were circulated. |
| `INVITE_DATE` | The date the invitation email was sent. |
| `DRAFT` | `True` keeps the banner and `noindex`. `False` publishes. |
| `DIVISIONS` | The five divisions: fields, leads, information managers, stations. Drives the channel graphic, the cards and all five division pages. |

Nothing derived from these is written twice. To advance the project from station 5 to 6, change
one number and rerun.

Longer content — the 21 stations, the three stages, the ten principles, the FAQ — is in plain
Python lists in the same file, near the top.

## Emblems

The three stage emblems are **alpha masks, not pictures**. The site fills each mask with that
stage's colour, so the artwork must be one flat ink on a near-white ground — no gradients, no
shading, no background panel.

They are generated, not hand-made:

```
source/icons/<name>_original.png   the artwork as delivered, full resolution
source/icons/make-emblems.py       trims, squares, downscales, writes both copies
source/icons/prompts/              the prompt that produced each figure
assets/<name>.png                  the 400x400 result — regenerated, never edited
```

To swap an emblem: drop the new artwork in as `source/icons/<name>_original.png`, run
`python3 make-emblems.py` from that folder, then rerun `build.py` in both site copies. The
script strips the background to transparency, removes a generator watermark from the
bottom-right corner, trims to the artwork, pads it square and restores the line weight lost to
downscaling. Superseded artwork is kept in `source/icons/superseded-<date>/`.

## Publishing

1. Open `build.py`, set `DRAFT = False`, run `python3 build.py`.
2. Commit and push.
3. **Settings → Pages → Source: Deploy from a branch → `main` / `/ (root)` → Save.**

Live about a minute later. Keep the folder structure — `index.html` loads the fonts and emblems
by relative path.

## Browser support

Built for current Chrome, Safari, Firefox and Edge. It uses CSS `mask-image`, `:has()`,
`aspect-ratio`, logical properties and `<details>`. With JavaScript disabled the page still
renders completely: the trace is drawn, the collapsed sections are open, and the pie shows
native tooltips.

**Not yet tested on real Safari or iOS** — only headless Chromium. Worth ten minutes on a real
iPhone before this goes public, since much of the audience is on one.

## Not done yet

- No favicon, `404.html` or `robots.txt`.
- Persian: the layout uses logical CSS properties throughout so it will mirror, but there are no
  `[dir="rtl"]` rules yet, so the hero trace will not flip. Persian copy needs a native speaker,
  not machine translation.
- No social preview tags, deliberately — decide that with the co-founders.

## Credits

Design and build: a chart-recorder readout — one ink trace across 21 stations, stopped where the
project actually is. Type is Archivo and Martian Mono, both open source.

The three stage emblems were generated for this project and replaced on 10 August 2026 with the
current dotted-construction set — a Persepolis gateway for GoNDISHAPUR, a Simorgh in a graduated
ring for Sci-MORGH, and Ibn Sina above an open book for AVICENNA. The prompt for each is kept in
`source/icons/prompts/`.

Content is taken from the Iran-LIFT invitation email of 1 March 2026 and the public Stage 1
registration form. Nothing about any participant is published beyond the aggregate field chart.
