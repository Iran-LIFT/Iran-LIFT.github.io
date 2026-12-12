# Iran-LIFT

A static site for **Iran-LIFT**, a non-profit, diaspora-led network that matches Iranian STEM
researchers worldwide by their own research keywords, gathers them into small teams, and
publishes together. Stage 1 is **GoNDISHAPUR**.

> **This site is for Iran-LIFT's bio-related fields.** The project itself is
> presented in full and unchanged — all three stages, all twenty-one stations, all twenty fields
> in the registry figures. What the site claims for itself is narrower: the six bio-related fields,
> run by the team listed in `#who` (`LEAD`, `INFO` and `TEAM` in `build.py`). `BIO_FIELDS` in `build.py` is where that is set. The page does not discuss fields
> outside it.

> **Status: live.** Approved by the Iran-LIFT co-founders and released on 10 December 2026.
> `DRAFT = False` in `build.py`: no draft banner, and the page is open to search engines.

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
index.html    the site — one page
site.css      the stylesheet, shared by every page
site.js       the script, shared by every page
theme.css     the site styles (live: Atlas) and the new icon set
theme.js      builds the header, icons and each style's signature piece
favicon.svg   the tab icon, drawn from the logo's LIFT letters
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

The position readout and the ☰ button open the same menu, listing the ten sections of the page.
The readout tracks which section you are in as you scroll.

Below 640px the position readout is hidden so the menu and form buttons always fit; the menu
itself is unchanged. Menu contents come from `SECTIONS`.

## Bio-Related Fields

`BIO_FIELDS` near the top of `build.py` lists the six fields the site is for. `LEAD`, `INFO`
and `TEAM` name the team shown in `#who`, `SCHOLAR` holds their Google Scholar IDs, and `OPPORTUNITIES` fills `#gain`. Everything else follows: the `#bio` section, the
share quoted in its caption, which pie slices and ranked bars carry green ink, and the roles
printed in `#who`. Nothing is typed twice, so the copy and the figures cannot disagree.

All twenty fields still appear wherever the registry itself is described — the pie and the
ranked bars are Iran-LIFT's record, not the site's, and nothing is dropped from them. The page
simply does not discuss fields outside the six.

The build refuses to run if one of the six is not a real field or is listed twice — a wrong
number fails the build instead of getting published.

## Editing

Install nothing. Python 3 only.

```bash
python3 build.py
```

A handful of things at the top of `build.py` control everything that changes over time:

| Variable | What it drives |
|---|---|
| `CURRENT` | The station the project is on. Updates the hero trace, the pen, the rail length, where the station list collapses, and eight sentences of copy. |
| `FIELDS` | The field percentages. Redraws both the pie and the ranked bars. |
| `SNAPSHOT` | The date those percentages were circulated. |
| `INVITE_DATE` | The date the invitation email was sent. |
| `DRAFT` | `True` keeps the banner and `noindex`. `False` publishes. |
| `BIO_FIELDS` | The six fields the site is for. Drives the `#bio` section, the green slices and bars, and every share quoted in the copy. |
| `LEAD` / `INFO` / `TEAM` | The team shown in `#who`, in that order. |

Nothing derived from these is written twice. To advance the project from station 5 to 6, change
one number and rerun.

Longer content — the 21 stations, the three stages, the ten principles, the FAQ — is in plain
Python lists in the same file, near the top.

## Style preview (test page)

`test/index.html` is the same page with a style switcher on top (Paper, which is the live look,
Institute, Atlas, Portal, Microscopy, Journal, Nordic, Story and Heritage), so the co-founders can choose a new look before anything changes on the
live page. `build.py` writes it from the live page. The styles live in `theme.css` and `theme.js` at the root,
edited by hand, and `LIVE_STYLE` in `build.py` sets the live look (Atlas, chosen 12 Dec 2026). It is not linked from the site and is
marked `noindex`. Open it at `/test/`, or link straight to one style with `/test/?style=heritage`.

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

- No `404.html` or `robots.txt`. (The favicon, `favicon.svg`, is drawn from the logo's LIFT letters.)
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
