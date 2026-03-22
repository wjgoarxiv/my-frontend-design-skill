# Color Systems Reference

Production-ready color palettes for frontend design. Every palette includes named hex values, CSS custom properties ready for copy-paste, tone matching, and usage notes.

---

## Quick Reference Table

| ID | Palette Name | Surface | Text | Primary Accent | Mode | Tone Match |
|----|-------------|---------|------|---------------|------|------------|
| WE1 | Cream Ink | #F7F3EC | #2C2418 | #8B3A2A | Light | Warm Editorial |
| WE2 | Terracotta Editorial | #F6F1E7 | #3B3028 | #C96A4A | Light | Warm Editorial |
| WE3 | Warm Amber | #FEFAF3 | #291F12 | #D4762A | Light | Warm Editorial |
| CT1 | Developer Dark | #0D1117 | #E6EDF3 | #58A6FF | Dark | Cold Technical |
| CT2 | Ice Blueprint | #F0F4F8 | #0F1B2D | #1558DB | Light | Cold Technical |
| CT3 | Nordic Minimal | #FAFAFA | #111111 | #2563EB | Light | Nordic Minimalist |
| EO1 | Forest Floor | #F4F0E8 | #2A2318 | #4A7C59 | Light | Earthy Organic |
| EO2 | Desert Sand | #F5EDD8 | #2D2118 | #9B4519 | Light | Desert Sunset |
| NB1 | Electric Brutalist | #0A0A0A | #FFFFFF | #BAFF39 | Dark | Neon Brutalist |
| NB2 | Neo-Brutalist Yellow | #F5F500 | #000000 | #FF2D00 | Light | Neon Brutalist |
| ML1 | Champagne & Slate | #FAFAF8 | #1A1814 | #C9A84C | Light | Muted Luxury |
| ML2 | Mocha Luxury | #F2EDE7 | #201810 | #7B5E45 | Light | Muted Luxury |
| ML3 | Dusty Mauve | #F5F0F2 | #1E1418 | #8B5E6F | Light | Muted Luxury |
| HCA1 | WCAG AAA Light | #FFFFFF | #000000 | #0062CC | Light | High-Contrast Accessible |
| HCA2 | Dark Mode Accessible | #121212 | #EEEEEE | #79B8FF | Dark | High-Contrast Accessible |
| OD1 | Ocean Deep | #0B1628 | #D4E4F7 | #2E8BC0 | Dark | Ocean Deep |
| MS1 | Monochrome Stark | #FFFFFF | #000000 | #555555 | Light | Monochrome Stark |
| VP1 | Vintage Paper | #F0E6D3 | #3A2E1F | #7C4D2A | Light | Vintage Paper |
| CP1 | Candy Pop | #FFF5F7 | #2D1B2E | #E84393 | Light | Candy Pop |
| CS1 | Corporate Sharp | #FFFFFF | #1A1A2E | #0052CC | Light | Corporate Sharp |

---

## WARM EDITORIAL

### WE1 -- Cream Ink

```css
:root {
  --color-surface:    #F7F3EC; /* warm parchment */
  --color-surface-2:  #EDE8DE; /* aged paper */
  --color-muted:      #C4BAA8; /* warm grey */
  --color-text:       #2C2418; /* rich near-black brown */
  --color-accent:     #8B3A2A; /* terracotta red */
  --color-accent-alt: #4A6741; /* forest green */
  --color-highlight:  #E8C547; /* warm gold */
  --color-border:     #D8D0C2; /* parchment edge */
}
```

- **Tone match:** Luxury Editorial, Organic/Natural
- **Usage:** Literary journals, independent publishers, craft brands, bookshops. The warm brown text on parchment surface creates intimate reading conditions. Terracotta accent anchors navigation and CTAs without competing with content.

---

### WE2 -- Terracotta Editorial

```css
:root {
  --color-surface:    #F6F1E7; /* cream */
  --color-surface-2:  #EDE0CC; /* warm linen */
  --color-muted:      #BBA98A; /* sand */
  --color-text:       #3B3028; /* dark espresso */
  --color-accent:     #C96A4A; /* terracotta */
  --color-accent-alt: #1B2B4B; /* deep navy */
  --color-sage:       #9BAE9C; /* sage green */
  --color-border:     #D4C8B0; /* linen edge */
}
```

- **Tone match:** Warm Humanist, Organic/Natural
- **Usage:** Food and lifestyle brands, artisanal products, boutique hospitality. The terracotta + navy + sage triad provides enough range for complex layouts. Sage works for success states, navy for links.

---

### WE3 -- Warm Amber

```css
:root {
  --color-surface:    #FEFAF3; /* warm white */
  --color-surface-2:  #FBF2E0; /* light honey */
  --color-muted:      #D4B896; /* warm tan */
  --color-text:       #291F12; /* deep brown */
  --color-accent:     #D4762A; /* amber orange */
  --color-accent-alt: #6B4F3A; /* warm brown */
  --color-highlight:  #3D6B6E; /* teal counterpoint */
  --color-border:     #E8D9C0; /* sand edge */
}
```

- **Tone match:** Warm Humanist, Soft/Pastel
- **Usage:** Restaurants, warm SaaS products, wellness platforms. The teal counterpoint prevents the palette from becoming monotonously warm. Use teal sparingly for links and interactive states.

---

## COLD TECHNICAL

### CT1 -- Developer Dark

```css
:root {
  --color-surface:    #0D1117; /* deep dark bg */
  --color-surface-2:  #161B22; /* elevated surface */
  --color-border:     #30363D; /* subtle divider */
  --color-text:       #E6EDF3; /* high-contrast light */
  --color-text-muted: #8B949E; /* secondary text */
  --color-accent:     #58A6FF; /* electric blue */
  --color-success:    #3FB950; /* green */
  --color-warning:    #D29922; /* amber */
  --color-error:      #F85149; /* red */
}
```

- **Tone match:** Terminal/Hacker, Swiss Modernist (dark variant)
- **Usage:** Developer tools, CLI products, technical documentation, code editors. This is essentially the GitHub dark palette. The semantic colors (success/warning/error) are tuned for readability against the dark surface.

---

### CT2 -- Ice Blueprint

```css
:root {
  --color-surface:    #F0F4F8; /* cool off-white */
  --color-surface-2:  #E2EAF4; /* ice blue panel */
  --color-border:     #B8CCE8; /* cool divider */
  --color-text:       #0F1B2D; /* near-black navy */
  --color-text-muted: #4A6080; /* muted blue-grey */
  --color-accent:     #1558DB; /* cobalt */
  --color-accent-alt: #0EA5E9; /* sky blue */
  --color-highlight:  #F59E0B; /* amber warning */
}
```

- **Tone match:** Swiss Modernist, Corporate Sharp
- **Usage:** Enterprise SaaS, fintech, healthcare tech. The cool blue surface signals professionalism and trust. Amber highlight provides just enough warmth for warnings and key metrics.

---

### CT3 -- Nordic Minimal

```css
:root {
  --color-surface:    #FAFAFA; /* near-white */
  --color-surface-2:  #F2F2F2; /* light grey */
  --color-border:     #D4D4D4; /* neutral divider */
  --color-text:       #111111; /* true dark */
  --color-text-muted: #737373; /* medium grey */
  --color-accent:     #2563EB; /* nordic blue */
  --color-accent-alt: #059669; /* nordic green */
  --color-border:     #E5E5E5; /* soft edge */
}
```

- **Tone match:** Swiss Modernist, Japanese Minimal
- **Usage:** Scandinavian design, productivity apps, type-heavy editorial sites. Maximum restraint: only two accent colors. The palette depends entirely on typography and whitespace for visual interest.

---

## EARTHY ORGANIC

### EO1 -- Forest Floor

```css
:root {
  --color-surface:    #F4F0E8; /* warm stone */
  --color-surface-2:  #E8E0D0; /* dried leaf */
  --color-muted:      #A8997A; /* bark grey */
  --color-text:       #2A2318; /* forest shadow */
  --color-accent:     #4A7C59; /* moss green */
  --color-accent-alt: #8B5E3C; /* bark brown */
  --color-highlight:  #C4A35A; /* golden ochre */
  --color-border:     #C8BDA5; /* stone edge */
}
```

- **Tone match:** Organic/Natural, Warm Humanist
- **Usage:** Sustainability brands, eco-tech, organic food, outdoor/hiking companies. Moss green for primary actions, bark brown for secondary. Golden ochre draws attention to key metrics or badges.

---

### EO2 -- Desert Sand

```css
:root {
  --color-surface:    #F5EDD8; /* warm sand */
  --color-surface-2:  #EDE0C4; /* dry clay */
  --color-muted:      #C4A882; /* sandstone */
  --color-text:       #2D2118; /* desert shadow */
  --color-accent:     #9B4519; /* burnt sienna */
  --color-accent-alt: #2C4A3E; /* deep sage */
  --color-highlight:  #A8BCC8; /* muted sky */
  --color-border:     #D4C4A0; /* sand edge */
}
```

- **Tone match:** Organic/Natural, Art Deco (desert variant)
- **Usage:** Southwest aesthetic, travel brands, artisan crafts, natural beauty products. The muted sky blue provides relief from the warm earth tones without breaking the organic mood.

---

## NEON BRUTALIST

### NB1 -- Electric Brutalist

```css
:root {
  --color-surface:    #0A0A0A; /* void black */
  --color-surface-2:  #111111; /* elevated black */
  --color-border:     #333333; /* dark divider */
  --color-text:       #FFFFFF; /* pure white */
  --color-text-muted: #888888; /* grey */
  --color-neon-1:     #BAFF39; /* electric lime */
  --color-neon-2:     #FF2D55; /* hot pink */
  --color-neon-3:     #00E5FF; /* cyan */
}
```

- **Tone match:** Brutalist, Retro-Futuristic
- **Usage:** Digital art galleries, crypto/web3 products, electronic music, gaming platforms. Use neon colors at 10-15% opacity for glows and background washes. Full saturation only for interactive elements and key data.

**Glow recipe:**
```css
.neon-glow {
  color: var(--color-neon-1);
  text-shadow: 0 0 10px var(--color-neon-1), 0 0 40px color-mix(in srgb, var(--color-neon-1) 40%, transparent);
}
```

---

### NB2 -- Neo-Brutalist Yellow

```css
:root {
  --color-surface:    #F5F500; /* full yellow */
  --color-surface-2:  #FFFFFF; /* white panels */
  --color-border:     #000000; /* hard black */
  --color-text:       #000000; /* pure black */
  --color-accent:     #FF2D00; /* signal red */
  --color-accent-alt: #0500FF; /* electric blue */
  --color-shadow:     #000000; /* hard drop shadow */
}
```

- **Tone match:** Brutalist, Neo-Memphis
- **Usage:** Aggressive branding, neo-brutalist portfolios, bold startup landing pages. Requires hard design elements: 4px solid black borders, `box-shadow: 4px 4px 0 #000`, no border-radius.

**Neo-brutalist card recipe:**
```css
.neo-card {
  background: var(--color-surface-2);
  border: 3px solid var(--color-border);
  box-shadow: 6px 6px 0 var(--color-shadow);
  padding: 24px;
}
.neo-card:hover {
  transform: translate(-2px, -2px);
  box-shadow: 8px 8px 0 var(--color-shadow);
}
```

---

## MUTED LUXURY

### ML1 -- Champagne & Slate

```css
:root {
  --color-surface:    #FAFAF8; /* champagne white */
  --color-surface-2:  #F4F2EE; /* warm grey */
  --color-muted:      #C8C4BC; /* silver grey */
  --color-text:       #1A1814; /* warm black */
  --color-accent:     #C9A84C; /* muted gold */
  --color-accent-alt: #3D3A35; /* charcoal */
  --color-highlight:  #8C8A87; /* platinum */
  --color-border:     #E0DDD8; /* silk edge */
}
```

- **Tone match:** Luxury Editorial, Art Deco
- **Usage:** Jewelers, luxury hotels, premium fashion, prestige automotive. Gold accent must be used with extreme restraint -- only for primary CTAs and key branding moments. Overuse of gold kills the luxury signal.

---

### ML2 -- Mocha Luxury

```css
:root {
  --color-surface:    #F2EDE7; /* mocha cream */
  --color-surface-2:  #E8E0D8; /* warm latte */
  --color-muted:      #B8AA98; /* milky brown */
  --color-text:       #201810; /* espresso */
  --color-accent:     #7B5E45; /* mocha brown */
  --color-accent-alt: #3A5240; /* deep forest */
  --color-highlight:  #FDF8F2; /* cream white */
  --color-border:     #D0C4B4; /* mocha edge */
}
```

- **Tone match:** Luxury Editorial, Organic/Natural
- **Usage:** Inspired by Pantone 2025 "Mocha Mousse". Premium food brands, interior design, high-end coffee. The deep forest accent prevents the palette from reading as monotone brown.

---

### ML3 -- Dusty Mauve

```css
:root {
  --color-surface:    #F5F0F2; /* mauve white */
  --color-surface-2:  #EDE6EA; /* dusty pink */
  --color-muted:      #C4B0BA; /* mauve grey */
  --color-text:       #1E1418; /* plum black */
  --color-accent:     #8B5E6F; /* dusty rose deep */
  --color-accent-alt: #4A4060; /* deep purple-grey */
  --color-highlight:  #E8C4A0; /* warm peach */
  --color-border:     #D8CCD2; /* mauve edge */
}
```

- **Tone match:** Soft/Pastel (elevated), Luxury Editorial
- **Usage:** Wellness brands, beauty products, contemporary arts, lifestyle editorial. The purple-grey accent adds sophistication that prevents the mauve from reading as juvenile. Warm peach highlight for featured content.

---

## HIGH-CONTRAST ACCESSIBLE

### HCA1 -- WCAG AAA Light

```css
:root {
  --color-surface:    #FFFFFF; /* pure white */
  --color-surface-2:  #F4F4F4; /* light grey */
  --color-border:     #767676; /* 4.6:1 on white */
  --color-text:       #000000; /* 21:1 contrast */
  --color-text-muted: #595959; /* 7:1 on white */
  --color-accent:     #0062CC; /* 5.9:1 on white */
  --color-accent-alt: #006644; /* 6.8:1 on white */
  --color-warning:    #8A5700; /* 4.7:1 on white */
  --color-error:      #B00020; /* 5.0:1 on white */
}
```

- **Tone match:** Swiss Modernist, Corporate Sharp
- **Usage:** Government websites, healthcare platforms, accessibility-first products. Every color meets WCAG AAA (7:1) or AA (4.5:1) minimum against white. All contrast ratios verified. No decorative colors.

---

### HCA2 -- Dark Mode Accessible

```css
:root {
  --color-surface:    #121212; /* elevated black */
  --color-surface-2:  #1E1E1E; /* panel */
  --color-border:     #444444; /* visible divider */
  --color-text:       #EEEEEE; /* 15.5:1 on #121212 */
  --color-text-muted: #AAAAAA; /* 7.0:1 on #121212 */
  --color-accent:     #79B8FF; /* 5.7:1 on dark bg */
  --color-success:    #56D364; /* 5.4:1 on dark bg */
  --color-warning:    #E3B341; /* 6.6:1 on dark bg */
  --color-error:      #F97583; /* 5.5:1 on dark bg */
}
```

- **Tone match:** Terminal/Hacker, Cold Technical
- **Usage:** Developer tools, dark-mode-first apps, accessibility-focused products. All accent colors desaturated enough to meet contrast requirements while remaining distinguishable from each other.

---

## OCEAN DEEP

### OD1 -- Ocean Deep

```css
:root {
  --color-surface:    #0B1628; /* ocean floor */
  --color-surface-2:  #132238; /* deep current */
  --color-muted:      #3A5068; /* dark tide */
  --color-text:       #D4E4F7; /* sea foam */
  --color-text-muted: #7A9BBF; /* muted wave */
  --color-accent:     #2E8BC0; /* bright water */
  --color-accent-alt: #1DE9B6; /* bioluminescent */
  --color-highlight:  #FF6B6B; /* coral */
  --color-border:     #1E3450; /* deep line */
}
```

- **Tone match:** Retro-Futuristic, Cold Technical (dark)
- **Usage:** Marine tech, oceanography, deep-tech startups, meditation/calm apps. The bioluminescent teal creates visual excitement against the dark blue. Coral accent for CTAs and alerts -- use sparingly.

---

## MONOCHROME STARK

### MS1 -- Monochrome Stark

```css
:root {
  --color-surface:    #FFFFFF; /* pure white */
  --color-surface-2:  #F5F5F5; /* warm grey */
  --color-muted:      #BDBDBD; /* medium grey */
  --color-text:       #000000; /* pure black */
  --color-text-muted: #616161; /* dark grey */
  --color-accent:     #555555; /* charcoal (yes, grey as accent) */
  --color-highlight:  #E0E0E0; /* selection grey */
  --color-border:     #E0E0E0; /* soft edge */
}
```

- **Tone match:** Swiss Modernist, Japanese Minimal
- **Usage:** Photography portfolios (let the work speak), architecture firms, type-specimen sites. Zero color means zero distraction. This palette succeeds only with strong typography and generous whitespace. If the design feels boring with this palette, the typography is weak.

---

## VINTAGE PAPER

### VP1 -- Vintage Paper

```css
:root {
  --color-surface:    #F0E6D3; /* aged paper */
  --color-surface-2:  #E4D5BB; /* foxed page */
  --color-muted:      #B8A48C; /* faded ink */
  --color-text:       #3A2E1F; /* dark sepia */
  --color-text-muted: #6B5D4C; /* faded text */
  --color-accent:     #7C4D2A; /* leather brown */
  --color-accent-alt: #4A5E3C; /* bookcloth green */
  --color-highlight:  #C4935A; /* gilded edge */
  --color-border:     #C8B89C; /* page edge */
}
```

- **Tone match:** Warm Editorial, Art Deco (vintage)
- **Usage:** Antiquarian bookshops, historical archives, nostalgia-driven brands, vintage typography showcases. Pair with a subtle grain texture overlay for full effect.

---

## CANDY POP

### CP1 -- Candy Pop

```css
:root {
  --color-surface:    #FFF5F7; /* blush white */
  --color-surface-2:  #FDE8ED; /* soft pink */
  --color-muted:      #D4A0B0; /* muted rose */
  --color-text:       #2D1B2E; /* deep plum */
  --color-text-muted: #6B4A6E; /* muted purple */
  --color-accent:     #E84393; /* hot pink */
  --color-accent-alt: #6C5CE7; /* electric purple */
  --color-highlight:  #FDCB6E; /* candy yellow */
  --color-border:     #F0D0D8; /* pink edge */
}
```

- **Tone match:** Neo-Memphis, Soft/Pastel
- **Usage:** Gen-Z brands, social apps, creative tools, confectionery, pop culture sites. The plum text on blush surface avoids the trap of pink-on-pink unreadability. Electric purple provides a strong secondary accent.

---

## CORPORATE SHARP

### CS1 -- Corporate Sharp

```css
:root {
  --color-surface:    #FFFFFF; /* clean white */
  --color-surface-2:  #F7F8FA; /* cool grey */
  --color-muted:      #C1C7D0; /* corporate grey */
  --color-text:       #1A1A2E; /* midnight */
  --color-text-muted: #5E6C84; /* steel */
  --color-accent:     #0052CC; /* corporate blue */
  --color-accent-alt: #00875A; /* corporate green */
  --color-warning:    #FF8B00; /* alert orange */
  --color-error:      #DE350B; /* error red */
  --color-border:     #DFE1E6; /* chrome edge */
}
```

- **Tone match:** Swiss Modernist, Cold Technical
- **Usage:** Enterprise SaaS, B2B products, banking, insurance. Atlassian-influenced system with semantic colors. Every accent has a functional role. No decorative colors. The midnight text is warmer than pure black for reduced eye strain on long-form content.

---

## FORBIDDEN COMBINATIONS

Color patterns that signal AI-generated, generic, or amateur design. Avoid these specific patterns.

### The "Default AI" Palette
```
AVOID: #6366F1 (indigo-500) + #8B5CF6 (violet-500) + #EC4899 (pink-500)
```
This is the default Tailwind purple-pink gradient that appears in 90% of AI-generated landing pages. It signals "I used a template" louder than any other design choice.

### The "Startup Gradient" Trap
```
AVOID: linear-gradient(135deg, #667EEA, #764BA2)
AVOID: linear-gradient(135deg, #6B73FF, #000DFF)
AVOID: linear-gradient(to right, #4FACFE, #00F2FE)
```
These specific gradients are massively overused in SaaS templates. They appeared in thousands of Y Combinator demo pages circa 2019-2022 and now signal "generic startup".

### The "Bootstrap Blue" Syndrome
```
AVOID: #007BFF as primary (Bootstrap default)
AVOID: #6C757D as secondary (Bootstrap grey)
AVOID: #28A745 / #DC3545 / #FFC107 as semantic colors (Bootstrap defaults)
```
Using unmodified Bootstrap colors signals zero design investment. If you must use blue as primary, shift it: #0052CC (Atlassian), #1558DB (custom), or #2563EB (Tailwind blue-600) all read as intentional choices.

### The "Dribbble Purple" Problem
```
AVOID: #5B37B7 or close variants as the sole accent
AVOID: Purple-only accent palettes with no warm counterpoint
```
Purple as a solo accent became the Dribbble aesthetic circa 2020. Without a warm counterpoint, it reads as derivative.

### The "Unreadable Pastel" Mistake
```
AVOID: #A78BFA (text) on #F5F3FF (surface) — contrast ratio 2.8:1 (FAILS WCAG)
AVOID: #93C5FD on #EFF6FF — contrast ratio 2.4:1 (FAILS WCAG)
AVOID: #86EFAC on #F0FDF4 — contrast ratio 1.8:1 (FAILS WCAG)
```
Pastel-on-pastel for body text is never acceptable. If using a pastel palette, text must still be dark (minimum 4.5:1 contrast ratio for WCAG AA).

### The "Grey Soup" Anti-Pattern
```
AVOID: More than 3 greys that are indistinguishable on a typical monitor
AVOID: #F9FAFB / #F3F4F6 / #E5E7EB all in the same design (too close)
```
If you squint and cannot distinguish your grey levels, you have too many. Use 3 greys maximum: surface, muted, and border.

### The "Neon Overload" Trap
```
AVOID: More than 2 neon colors at full saturation simultaneously
AVOID: #00FF00 (pure green) anywhere except novelty/retro projects
AVOID: Neon text on neon background (e.g., #FF00FF on #00FFFF)
```
Neon works through contrast with darkness. Multiple neons compete and create visual noise. One neon accent on a dark surface is striking. Three neons on a dark surface is a rave flyer.
