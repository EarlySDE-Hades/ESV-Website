# ESV website design language

How the Earlyseed Ventures site looks, moves and reads, and why. Use it when adding a page, a section or a drawing, so new work feels like it was always there.

The values in this document come from `css/styles.css`. If the two ever disagree, the stylesheet wins. Please update this file when that happens.

---

## 1. The idea in one line

**A quiet, editorial investment bank: warm paper tones, a classic serif, one confident purple, and motion that feels physical but never shows off.**

Five principles follow from that:

1. **Warm, not corporate.** The palette comes from paper, sand and terracotta, not banking blue. Purple is the one bright colour, and it marks what you can act on.
2. **Editorial type.** A bookish serif for anything you read as a headline or a name. A clean sans for anything you use: buttons, labels, forms, data.
3. **Calm by default, alive on contact.** Pages are still until you scroll or touch them. Then things settle into place, respond the moment you press, and can be interrupted.
4. **Drawn, not stock.** Ideas are shown with flat, hand-built drawings in ESV colours, and real people with real photos. No stock imagery.
5. **Plain words, real numbers.** Short sentences, Indian number formats and no invented figures. Interactive tools carry a clear disclaimer.

---

## 2. Colour

### Brand palette

These are defined as tokens on `:root`.

| Token | Hex | Used for |
|---|---|---|
| `--crema` | `#F7ECE2` | Warm panels, article summaries, checklist rows, company page bands |
| `--fair` | `#F4F4F4` | The page background (`--bg`) |
| `--slate` | `#A39B95` | Quiet details |
| `--sand` | `#D3C1A9` | Portrait backgrounds, the footer, secondary fills in drawings |
| `--bronze` | `#D5AE8F` | Supporting fill in drawings |
| `--golden-glow` | `#CB8C7C` | Eyebrow labels, hairline rules, warm accents in charts |
| `--pastel-purple` | `#CEAAFD` | Soft highlights |
| `--purple` | `#745FFD` | The action colour: focus rings, active states, chart highlights |

### Working colours

These are derived from the palette for legibility.

| Token or value | Hex | Why it exists |
|---|---|---|
| `--ink` | `#111111` | Body text and headings |
| `--ink-2` | `#3A3533` | Secondary text |
| `--ink-3` | `#6B6460` | Captions, hints |
| `--rule` | `#DFC0B8` | Hairline dividers (golden glow at about 55% on fair) |
| `--pill-bg` | `#D9D5F5` | Lavender button fill |
| Deep ink | `#4B38D8` | Purple text, links and "View profile" labels. It's a darker cut of `--purple` that passes 4.5:1 contrast on the page. |
| Eyebrow brown | `#9A5B4C` | Eyebrow text. It's a darker cut of golden glow, for the same contrast reason. |

### Rules of thumb

- **The page is fair grey, warmth comes in blocks.** Use crema or sand panels to group things, not borders everywhere.
- **Purple means "you can do something here".** Buttons, links, focus and the highlighted bar in a chart. Don't use it as decoration.
- **Small text never uses the raw brand colours.** Use deep ink `#4B38D8` for purple text and `#9A5B4C` for warm labels.
- **Drawings use less purple, not more.** Purple is one accent among sand, bronze, golden glow and crema (see section 7).

---

## 3. Typography

| Role | Face | Notes |
|---|---|---|
| Headlines, names, titles, big numbers, pull quotes | **Sorts Mill Goudy** (`--font-serif`) | Always set `font-variant-numeric: lining-nums` where numbers appear, because Goudy's default old-style figures look uneven in data |
| Body, buttons, labels, forms, tables | **Inter** (`--font-sans`) | 16px base, 1.5 line height |
| Prologue page only | IBM Plex Sans | Prologue's own brand, loaded on that page alone |

**Patterns you'll see everywhere:**

- **Section title:** Goudy at 26 to 31px (`clamp(1.625rem, 2.4vw, 1.9375rem)`), centred, slight negative tracking, `text-wrap: balance` so there are no lonely last words.
- **Eyebrow:** a small label above a title. Inter 12px, weight 500, uppercase, tracking `0.12em`, in eyebrow brown. It names the section or the series ("ABOUT US", "NEXT PROFILE", "Analyst Opinions · 22 Oct 2026").
- **Section sub:** Inter 14px in `--ink-3`, under the title.
- **Buttons:** Inter 13px, weight 600, uppercase, letter-spacing `0.01em`.
- **Long reading** (articles, profiles): sans body text at a comfortable measure. Company profiles use fully justified text.

---

## 4. Layout and spacing

| Token | Value | Meaning |
|---|---|---|
| `--container` | `1080px` | Content width; the outer width adds the gutters |
| `--gutter` | `clamp(16px, 4vw, 32px)` | Side padding. Phones get 16px, so nothing touches the screen edge. |
| `--header-h` | `88px` | The fixed header |
| Section rhythm | `clamp(80px, 10vw, 120px)` top padding | Generous space between sections; it shrinks on phones |

- **Centred heads, then a grid.** Most sections open with a centred eyebrow, title and sub, then content in a grid.
- **People grids** run five across on desktop, three on tablets and two on phones. When a row isn't full, the last cards sit centred (the Strategic Growth Partners: five, then two).
- **Fluid sizes** use `clamp()` throughout, so there are few hard breakpoints. The main ones are 1240px (the nav collapses into the menu button), 1100px, 720px and 560px.
- **No horizontal scroll** at any width. Wide tables scroll inside their own box.

---

## 5. Shape, surface and depth

- **Rounded, not bubbly.** Cards and photos use `--radius-card: 18px`; buttons and chips are full pills (`--radius-pill`).
- **Hairlines over boxes.** Separation comes from 1px `--rule` lines and soft panels, rarely from outlined boxes.
- **Shadows are whispers.** Buttons have an inner highlight on top and a 1 to 2px lilac shadow. Cards lift a little on hover; nothing floats high.
- **Glass for the chrome only.** The header becomes translucent frosted glass (`--glass-fill`, `blur(24px) saturate(170%)`) only once content scrolls beneath it, with a light rim instead of a divider. Content surfaces are opaque.
- **Dialogs** (team quick views) are white cards over a blurred, dimmed page.

---

## 6. Components

| Component | What it looks like | Where |
|---|---|---|
| **Pill button** | Lavender fill, deep purple uppercase label, 44px tall | "Pitch to us", "Invest with us", every primary action |
| **Ghost button** | Transparent with a thin purple ring | Secondary actions beside a pill ("Meet the team") |
| **Person card** | Square portrait on sand, serif name, small role under it, a "View profile +" link | Team, Growth Partners |
| **Profile page** | Portrait, serif name, role line, bio, a "Focus" list with hairline rows, an Affiliations row of logo tiles, then "Next profile" with a round arrow | `team-*` pages |
| **Company page** | A full-width drawn band in ESV colours, a balanced logo, justified text, founder photos, sector tags | `portfolio-*` pages |
| **Book cover** | Article covers drawn like book jackets: series name and part on top, drawing, title (3 lines at most), "Earlyseed Ventures" on the spine line | Perspectives |
| **Byline** | A white pill with the author's round photo, name and role | Articles |
| **Interactive tool** | A white card with labelled inputs, figures that update as you type, and a disclaimer box above and a fuller note below | Tools, and inside articles |
| **Logo tile** | White tile, logo balanced by visual area (not equal height), name underneath | Affiliations, partners |

---

## 7. Illustration

The drawings are a family: **flat shapes, no outlines on fills, a few strong silhouettes and a thin line for the ground.** They're built as inline SVG in `tools/perspectives/art.py` (articles) and `tools/portfolio/scenes.py` (company sectors).

- **Five colour slots, not fixed colours.** Every drawing paints with `--sx-a` to `--sx-e`. The page decides what those are, so one drawing works anywhere. The standard set:
  - `a`: pale crema
  - `b`: sand
  - `c`: golden glow
  - `d`: purple
  - `e`: bronze
- **Purple is a single accent.** One element per drawing at most carries it: the key object or the thing that matters.
- **Every company uses ESV colours,** even when its own brand is green or blue, so the portfolio reads as one collection. The company's logo carries its own colours.
- **Subject over decoration.** Each drawing shows the idea literally and simply: a shield, a jet and a gear for defence; a clock and rising coins for fundraising timing.
- **Diagrams inside articles follow the same rules.** Bars, share grids and waffle charts use golden glow against purple, on white or crema, with Goudy for the big numbers.

---

## 8. Photography

- **People are cut out and placed on sand** (`#D3C1A9`), cropped so every head is the same size in the frame. This makes a team of different photos look like one shoot. `tools/team/photos.py` handles the cropping.
- **Real photos only** for events and people. Event photos keep their colour; they aren't tinted.
- **Founder photos** on company pages are round crops.
- **Logos are balanced by visual area,** so a square mark and a wide wordmark carry the same weight.

---

## 9. Motion

Motion follows Apple's *Designing Fluid Interfaces*: respond instantly, move continuously, settle naturally, never block.

| What | How |
|---|---|
| **Press** | Buttons scale to `0.97` on pointer-down (`--dur-press: 100ms`), not on release |
| **UI transitions** | `--dur-ui: 280ms` with `--ease-out: cubic-bezier(0.22, 1, 0.36, 1)`; exits use the mirrored `--ease-in` and are a little quicker |
| **Scroll reveal** | Elements marked `data-reveal` rise 14px and fade in (600ms opacity, 800ms movement) when they enter the screen. Siblings stagger by 70ms using `--i`. |
| **Menus and popovers** | Grow out of the button that opened them and leave the same way |
| **Portfolio strip** | Drag 1:1, flick with momentum, rubber-band at the ends, spring to the nearest logo |
| **Diagrams** | Bars grow, grids fill and lines draw once, when first seen, and then stay still |
| **Hover** | Only on devices that can hover (`@media (hover: hover) and (pointer: fine)`), so taps never leave stuck states |

**What we don't do:** loop animations in reading areas, parallax that moves big areas, or motion that delays content.

---

## 10. Accessibility, built into the style

- **Contrast:** body and small text meet 4.5:1 (hence the deep ink and eyebrow brown cuts).
- **Focus:** a 2px purple outline with a 3px offset on every interactive element.
- **Tap targets:** at least 44px on touch screens, even when the label is small.
- **Preferences honoured:**
  - `prefers-reduced-motion`: reveals become plain fades and animations stop.
  - `prefers-reduced-transparency`: the glass header, search panel and mobile menu turn solid.
  - `prefers-contrast: more`: darker secondary text and rules, and outlined cards and buttons.
- **Phones:** inputs are 16px so iOS doesn't zoom; layouts are checked at 390px wide.

---

## 11. Voice and copy

- **Plain and short.** Explain finance the way you'd tell a smart friend. The Finance for the Fundraising-Curious series is the model.
- **No em or en dashes.** Use a colon, a comma or a new sentence.
- **Indian formats:** ₹, lakh and crore ("₹5 Lakh", "₹10 crore"); dates as "22 Oct 2026".
- **Never invent numbers.** Every figure comes from a source, a deck or the person it's about.
- **Titles of people:** "Mr." and "Ms." in partner bios; team bios are in the third person.
- **Tools say what they are:** indicative only, not financial advice, check with a legal advisor before signing anything.
- **Internal notes stay off the site.** HTML comments in templates are stripped at build time.

---

## 12. Adding something new: a checklist

1. Does it use only the tokens above? No new colours, fonts, radii or easings.
2. Is purple only on what's actionable, or on the one key element of a drawing?
3. Serif for what you read as a title, sans for what you use?
4. Does it work at 390px wide with no sideways scroll, and with 44px tap targets?
5. Does it reveal with `data-reveal`, and does it behave with reduced motion turned on?
6. Are the drawings flat, in `--sx-*` colours, with at most one purple accent?
7. Is the copy free of dashes and invented numbers?
