# Innovision 26 — design theme

The visual system behind the event site (https://adamas-tech-consulting.github.io/innovision-website/).
Use it for any Innovision page, microsite, email header or slide built in HTML.

- **CSS:** [`innovision-theme.css`](innovision-theme.css): tokens, base type, section themes, the INNOVISION | 26 lockup, buttons.
- **Source of truth:** the theme was taken from `../src.html`. If you change the site's look, change it there and re-copy, or tell the team.
- **Figma:** Innovision file `ZKdcwEwknsnOG7FF8QOcVm`. The theme follows the "Flex" page.

## Colour

| Token | Hex | Use |
|---|---|---|
| `--navy` | `#1C4484` | Innovision navy: headings, the wordmark on light backgrounds |
| `--navy-2` | `#31537D` | Secondary navy: eyebrow labels |
| `--v` | `#DD700B` | Innovision orange: the "26" in the lockup, used sparingly |
| `--v-2` | `#F08A2A` | Orange, lighter |
| `--accent` | `#1F6FE0` | Primary blue accent on light backgrounds, `<em>` in headings |
| `--accent-2` | `#5AA8FF` | Blue accent on dark backgrounds |
| `--midnight` | `#020617` | Dark section background |
| `--deep` | `#06103A` | Deep navy panels |
| `--glow` / `--cyan` | `#2F8BFF` / `#5CC8FF` | Glow and highlight on dark backgrounds, eyebrows on dark |
| `--paper` | `#F2F7FE` | Soft section background |
| `--text` | `#14213F` | Body text |
| `--muted` | `#51607F` | Secondary text |
| `--line` | `#D6E3F5` | Borders and dividers |

## Type

| Role | Family | Weights |
|---|---|---|
| Headings, buttons, labels | Montserrat | 500–800 (headings 700) |
| Lockup "26 / Kolkata" | Montserrat Alternates | 600, 700 |
| Body | Sora | 300–600 (body 400, 16px / 1.6) |

- **Eyebrows:** 12px Montserrat 600, uppercase, letter-spacing .28em.
- **Section headings:** `clamp(30px, 4.2vw, 48px)`.

## Backgrounds

- **Dark:** "Luminous Blue Arc on Midnight", `../assets/bg-arc-dark.jpg`. Use it with `.is-dark.bg-arc`; add `.bg-arc--flip` to mirror it.
- **Light:** "Luminous Blue Gradient Wave", `../assets/bg-wave-light.jpg`.
- **Plain:** `.is-light` (white) and `.is-soft` (paper).

## Lockup: INNOVISION | 26 Kolkata

```html
<span class="lockup" style="font-size:40px">
  <span class="lockup__mark"><!-- inline ../assets/innovision-wordmark.svg --></span>
  <i class="lockup__div"></i>
  <span class="lockup__yr"><b>26</b><small>Kolkata</small></span>
</span>
```

- **Size:** `font-size` sets the lockup's height.
- **Colour:** it is navy on light backgrounds and white inside `.is-dark` or with `.lockup--white`. The "26" is always orange.
- **The SVG must be inline:** it uses `currentColor`, so it can't go in an `<img>`.

## Buttons

`.btn` plus one of these:

- `.btn--v`: blue gradient, the primary action
- `.btn--navy`
- `.btn--line`: outline on light backgrounds
- `.btn--ghost`: glass button on dark backgrounds

## Logos

Partner and sponsor logos live in `../assets/`:

- **Partners:** AWS, Redington (colour and white versions)
- **Organiser:** Adamas (colour and white versions)
- **Sponsors:** `sponsor-*.png`
- **Media partner:** `media-telegraph.png`
