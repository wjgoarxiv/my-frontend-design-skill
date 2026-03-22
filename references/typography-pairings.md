# Typography Pairings Reference

Production-ready font pairing catalog for frontend design. Every pairing includes Google Fonts import URLs, CSS declarations, size scales, and weight guidance.

---

## Quick Reference Table

| ID | Display Font | Body Font | Tone | Scale Ratio |
|----|-------------|-----------|------|-------------|
| B1 | Space Grotesk | Space Mono | Brutalist | 72/16 (4.5:1) |
| B2 | Syne | DM Sans | Brutalist | 96/18 (5.3:1) |
| B3 | Bebas Neue | Darker Grotesque | Brutalist | 120/18 (6.7:1) |
| L1 | Cormorant Garamond | DM Sans | Luxury Editorial | 88/16 (5.5:1) |
| L2 | Playfair Display | Source Serif 4 | Luxury Editorial | 72/18 (4:1) |
| L3 | Libre Baskerville | Jost | Luxury Editorial | 64/16 (4:1) |
| L4 | Fraunces | Inter | Luxury Editorial | 80/16 (5:1) |
| RF1 | Rajdhani | JetBrains Mono | Retro-Futuristic | 80/16 (5:1) |
| RF2 | Chakra Petch | Exo 2 | Retro-Futuristic | 72/16 (4.5:1) |
| O1 | Lora | Nunito | Organic/Natural | 56/16 (3.5:1) |
| O2 | Spectral | Karla | Organic/Natural | 64/16 (4:1) |
| NM1 | Righteous | Quicksand | Neo-Memphis | 64/18 (3.6:1) |
| NM2 | Boogaloo | Mulish | Neo-Memphis | 72/16 (4.5:1) |
| SW1 | Barlow Condensed | Barlow | Swiss Modernist | 80/16 (5:1) |
| SW2 | IBM Plex Sans Condensed | IBM Plex Sans | Swiss Modernist | 72/16 (4.5:1) |
| J1 | Noto Serif JP | Noto Sans JP | Japanese Minimal | 64/16 (4:1) |
| J2 | Zen Kaku Gothic New | Work Sans | Japanese Minimal | 72/16 (4.5:1) |
| AD1 | Poiret One | Josefin Sans | Art Deco | 64/16 (4:1) |
| AD2 | Tenor Sans | Raleway | Art Deco | 72/16 (4.5:1) |
| SP1 | Gilda Display | Nunito | Soft/Pastel | 56/16 (3.5:1) |
| SP2 | Corben | Poppins | Soft/Pastel | 48/16 (3:1) |
| IN1 | Black Han Sans | Nanum Gothic | Industrial/Technical | 88/16 (5.5:1) |
| IN2 | Oswald | Source Code Pro | Industrial/Technical | 80/16 (5:1) |
| T1 | Share Tech Mono | Anonymous Pro | Terminal/Hacker | 48/16 (3:1) |
| T2 | Fira Code | IBM Plex Mono | Terminal/Hacker | 40/15 (2.7:1) |
| WH1 | Merriweather | Open Sans | Warm Humanist | 48/16 (3:1) |
| WH2 | Bitter | Cabin | Warm Humanist | 52/16 (3.3:1) |

---

## BRUTALIST

### B1 -- Raw Industrial

- **Display:** Space Grotesk (700, 800)
- **Body:** Space Mono (400, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700;800&family=Space+Mono:ital,wght@0,400;0,700;1,400&display=swap');
```

```css
:root {
  --font-display: 'Space Grotesk', sans-serif;
  --font-body: 'Space Mono', monospace;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}
```

- **Size scale:** 72px / 48px / 32px / 16px / 12px
- **Weight usage:** Display 800 for hero, Display 700 for section heads, Mono 400 for body, Mono 700 for labels
- **Tone:** Raw brutalist, developer portfolios, tech-forward brands. The geometric display + monospace body creates machine-like precision.

---

### B2 -- Aggressive Swiss

- **Display:** Syne (700, 800)
- **Body:** DM Sans (300, 400, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,700;1,9..40,400&display=swap');
```

```css
:root {
  --font-display: 'Syne', sans-serif;
  --font-body: 'DM Sans', sans-serif;

  --text-display: 6rem;     /* 96px */
  --text-heading: 4rem;     /* 64px */
  --text-subhead: 2.5rem;   /* 40px */
  --text-body: 1.125rem;    /* 18px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 96px / 64px / 40px / 18px / 14px
- **Weight usage:** Syne 800 for impact headlines, DM Sans 400 for body, DM Sans 300 for captions
- **Tone:** Aggressive, bold, contemporary brutalist. Syne's wide letterforms demand attention. Works for creative agencies and experimental portfolios.

---

### B3 -- Neo-Brutalist Bold

- **Display:** Bebas Neue (400 -- inherently all-caps condensed)
- **Body:** Darker Grotesque (400, 500, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Darker+Grotesque:wght@400;500;700&display=swap');
```

```css
:root {
  --font-display: 'Bebas Neue', sans-serif;
  --font-body: 'Darker Grotesque', sans-serif;

  --text-display: 7.5rem;   /* 120px */
  --text-heading: 5rem;     /* 80px */
  --text-subhead: 3rem;     /* 48px */
  --text-body: 1.125rem;    /* 18px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 120px / 80px / 48px / 18px / 14px
- **Weight usage:** Bebas Neue 400 for all display text (it is naturally heavy), Darker Grotesque 500 for body, 700 for emphasis
- **Tone:** Maximum impact neo-brutalism. Bebas Neue at 120px fills the viewport with authority. Pair with hard box-shadows and solid borders.

---

## LUXURY EDITORIAL

### L1 -- High Fashion

- **Display:** Cormorant Garamond (300 Light, 600 SemiBold, 600 SemiBold Italic)
- **Body:** DM Sans (300, 400)

```css
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,600;1,300;1,600&family=DM+Sans:ital,wght@0,300;0,400;1,300&display=swap');
```

```css
:root {
  --font-display: 'Cormorant Garamond', serif;
  --font-body: 'DM Sans', sans-serif;

  --text-display: 5.5rem;   /* 88px */
  --text-heading: 3.5rem;   /* 56px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}
```

- **Size scale:** 88px / 56px / 32px / 16px / 12px
- **Weight usage:** Cormorant 300 Light for elegant subheads, 600 Italic for hero pull-quotes, DM Sans 300 for airy body, 400 for interactive elements
- **Tone:** High fashion, luxury magazines, cosmetics. The extreme thinness of Cormorant 300 conveys exclusivity. Italics add editorial flair.

---

### L2 -- Literary Journal

- **Display:** Playfair Display (700, 900, 700 Italic)
- **Body:** Source Serif 4 (400, 400 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;1,8..60,400&display=swap');
```

```css
:root {
  --font-display: 'Playfair Display', serif;
  --font-body: 'Source Serif 4', serif;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1.125rem;    /* 18px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 72px / 48px / 28px / 18px / 14px
- **Weight usage:** Playfair 900 for hero headlines, 700 for section heads, 700 Italic for pull-quotes, Source Serif 400 for body, 400 Italic for emphasis
- **Tone:** Full serif stack for long-form editorial. Literary journals, book publishers, essay collections. Dramatic contrast between 900-weight headlines and 400-weight body text.

---

### L3 -- Modern Luxury Brand

- **Display:** Libre Baskerville (700 Bold, 700 Bold Italic)
- **Body:** Jost (300, 400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,700;1,700&family=Jost:ital,wght@0,300;0,400;0,500;1,300&display=swap');
```

```css
:root {
  --font-display: 'Libre Baskerville', serif;
  --font-body: 'Jost', sans-serif;

  --text-display: 4rem;     /* 64px */
  --text-heading: 2.5rem;   /* 40px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.8125rem;  /* 13px */
}
```

- **Size scale:** 64px / 40px / 24px / 16px / 13px
- **Weight usage:** Baskerville 700 for brand voice headlines, Jost 300 for spacious body text (luxury = air), Jost 500 for nav/buttons
- **Tone:** Contemporary luxury brands, high-end hospitality, premium e-commerce. The serif/geometric-sans contrast signals heritage meets modernity.

---

### L4 -- Minimal Luxury

- **Display:** Fraunces (variable: 100-900 weight, optical size 9-144, softness axis)
- **Body:** Inter (300, 400)

```css
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,100..900;1,9..144,100..900&family=Inter:wght@300;400&display=swap');
```

```css
:root {
  --font-display: 'Fraunces', serif;
  --font-body: 'Inter', sans-serif;

  --text-display: 5rem;     /* 80px */
  --text-heading: 3.25rem;  /* 52px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}

/* Variable font bonus: animate weight on hover */
.headline-hover {
  font-family: var(--font-display);
  font-variation-settings: 'opsz' 144, 'wght' 300, 'SOFT' 100;
  transition: font-variation-settings 0.4s ease;
}
.headline-hover:hover {
  font-variation-settings: 'opsz' 144, 'wght' 900, 'SOFT' 0;
}
```

- **Size scale:** 80px / 52px / 32px / 16px / 12px
- **Weight usage:** Fraunces at large optical size (opsz=144) for hero, variable weight for interactive effects, Inter 300 for body, 400 for UI text
- **Tone:** Minimal luxury with variable font capabilities. The softness axis in Fraunces allows tuning between sharp and rounded serifs. Ideal for brands that want interactive typographic moments.

---

## RETRO-FUTURISTIC

### RF1 -- Sci-Fi Terminal

- **Display:** Rajdhani (500, 700)
- **Body:** JetBrains Mono (400, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;700&family=JetBrains+Mono:ital,wght@0,400;0,700;1,400&display=swap');
```

```css
:root {
  --font-display: 'Rajdhani', sans-serif;
  --font-body: 'JetBrains Mono', monospace;

  --text-display: 5rem;     /* 80px */
  --text-heading: 3.5rem;   /* 56px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.8125rem;  /* 13px */
}
```

- **Size scale:** 80px / 56px / 32px / 16px / 13px
- **Weight usage:** Rajdhani 700 for sci-fi headlines (all-caps with `letter-spacing: 0.05em`), JetBrains Mono 400 for body, 700 for data readouts
- **Tone:** Sci-fi interfaces, space-themed sites, cyberpunk dashboards. Rajdhani's angular forms evoke futuristic HUDs. Pair with neon accents and dark backgrounds.

---

### RF2 -- Y2K Futurism

- **Display:** Chakra Petch (700 Bold)
- **Body:** Exo 2 (300, 400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Chakra+Petch:ital,wght@0,700;1,700&family=Exo+2:ital,wght@0,300;0,400;0,500;1,400&display=swap');
```

```css
:root {
  --font-display: 'Chakra Petch', sans-serif;
  --font-body: 'Exo 2', sans-serif;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}
```

- **Size scale:** 72px / 48px / 28px / 16px / 12px
- **Weight usage:** Chakra Petch 700 for brand/hero text (uppercase), Exo 2 300 for body text (futuristic lightness), 500 for UI elements
- **Tone:** Y2K revival, electronic music, gaming, tech startups. The sharp geometric angles of Chakra Petch contrast with Exo 2's softer technical forms.

---

## ORGANIC / NATURAL

### O1 -- Warm Organic

- **Display:** Lora (700 Bold, 400 Italic, 700 Bold Italic)
- **Body:** Nunito (400, 500, 600)

```css
@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,700;1,400;1,700&family=Nunito:wght@400;500;600&display=swap');
```

```css
:root {
  --font-display: 'Lora', serif;
  --font-body: 'Nunito', sans-serif;

  --text-display: 3.5rem;   /* 56px */
  --text-heading: 2.5rem;   /* 40px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 56px / 40px / 24px / 16px / 14px
- **Weight usage:** Lora 700 for headlines, Lora 700 Italic for editorial pull-quotes, Nunito 400 for body, 600 for emphasis
- **Tone:** Warm, approachable, organic. Food blogs, wellness brands, sustainable products. Lora's brush-like serifs + Nunito's rounded terminals create human warmth.

---

### O2 -- Earthy Artisanal

- **Display:** Spectral (800 ExtraBold, 600 Italic)
- **Body:** Karla (400, 700, 400 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,800;1,600&family=Karla:ital,wght@0,400;0,700;1,400&display=swap');
```

```css
:root {
  --font-display: 'Spectral', serif;
  --font-body: 'Karla', sans-serif;

  --text-display: 4rem;     /* 64px */
  --text-heading: 2.75rem;  /* 44px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.8125rem;  /* 13px */
}
```

- **Size scale:** 64px / 44px / 28px / 16px / 13px
- **Weight usage:** Spectral 800 for strong serif headlines, 600 Italic for decorative subheads, Karla 400 for body, 700 for emphasis
- **Tone:** Artisan markets, craft brands, organic skincare, indie publishers. Spectral's literary character meets Karla's workhorse clarity.

---

## NEO-MEMPHIS

### NM1 -- Playful Memphis

- **Display:** Righteous (400)
- **Body:** Quicksand (500, 600, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Righteous&family=Quicksand:wght@500;600;700&display=swap');
```

```css
:root {
  --font-display: 'Righteous', sans-serif;
  --font-body: 'Quicksand', sans-serif;

  --text-display: 4rem;     /* 64px */
  --text-heading: 2.75rem;  /* 44px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1.125rem;    /* 18px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 64px / 44px / 28px / 18px / 14px
- **Weight usage:** Righteous 400 for retro display (single weight font), Quicksand 500 for body, 700 for buttons/labels
- **Tone:** Playful, retro, Memphis-design-inspired. Event sites, kids brands, creative studios. Both fonts share rounded geometry that creates visual cohesion.

---

### NM2 -- Bold Memphis

- **Display:** Boogaloo (400)
- **Body:** Mulish (400, 600, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Boogaloo&family=Mulish:ital,wght@0,400;0,600;0,700;1,400&display=swap');
```

```css
:root {
  --font-display: 'Boogaloo', sans-serif;
  --font-body: 'Mulish', sans-serif;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 72px / 48px / 32px / 16px / 14px
- **Weight usage:** Boogaloo 400 for fun display headlines (single weight), Mulish 400 for body, 600 for subheads, 700 for buttons
- **Tone:** Bold, fun, comic-adjacent. Festival branding, game UIs, children's education platforms. Boogaloo's casual brush strokes contrast with Mulish's clean geometry.

---

## SWISS MODERNIST

### SW1 -- Clean Swiss

- **Display:** Barlow Condensed (700, 800)
- **Body:** Barlow (400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Barlow:ital,wght@0,400;0,500;1,400&display=swap');
```

```css
:root {
  --font-display: 'Barlow Condensed', sans-serif;
  --font-body: 'Barlow', sans-serif;

  --text-display: 5rem;     /* 80px */
  --text-heading: 3.5rem;   /* 56px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}
```

- **Size scale:** 80px / 56px / 32px / 16px / 12px
- **Weight usage:** Condensed 800 for hero headlines, Condensed 700 for section heads, Barlow 400 for body, 500 for nav/buttons
- **Tone:** Single-superfamily pairing. Condensed display + regular body creates Swiss grid discipline. Architecture firms, design studios, editorial layouts. The width contrast replaces the need for serif/sans contrast.

---

### SW2 -- International Style

- **Display:** IBM Plex Sans Condensed (700)
- **Body:** IBM Plex Sans (400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@700&family=IBM+Plex+Sans:ital,wght@0,400;0,500;1,400&display=swap');
```

```css
:root {
  --font-display: 'IBM Plex Sans Condensed', sans-serif;
  --font-body: 'IBM Plex Sans', sans-serif;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.8125rem;  /* 13px */
}
```

- **Size scale:** 72px / 48px / 28px / 16px / 13px
- **Weight usage:** Plex Condensed 700 for headlines, Plex Sans 400 for body, 500 for UI elements
- **Tone:** Corporate Swiss modernism. SaaS products, technical documentation, enterprise dashboards. IBM's design heritage brings instant credibility to information-dense interfaces.

---

## JAPANESE MINIMAL

### J1 -- Zen Minimal

- **Display:** Noto Serif JP (700)
- **Body:** Noto Sans JP (400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@700&family=Noto+Sans+JP:wght@400;500&display=swap');
```

```css
:root {
  --font-display: 'Noto Serif JP', serif;
  --font-body: 'Noto Sans JP', sans-serif;

  --text-display: 4rem;     /* 64px */
  --text-heading: 2.75rem;  /* 44px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}
```

- **Size scale:** 64px / 44px / 28px / 16px / 12px
- **Weight usage:** Noto Serif JP 700 for display (restrained, not shouty), Noto Sans JP 400 for body, 500 for nav
- **Tone:** Full bilingual JP/EN support. Deliberate restraint and ma (negative space). Works for Japanese-aesthetic Western sites, tea brands, minimalist portfolios. Generous line-height (1.8+) is essential.

---

### J2 -- Contemporary Japanese

- **Display:** Zen Kaku Gothic New (700, 900)
- **Body:** Work Sans (400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@700;900&family=Work+Sans:ital,wght@0,400;0,500;1,400&display=swap');
```

```css
:root {
  --font-display: 'Zen Kaku Gothic New', sans-serif;
  --font-body: 'Work Sans', sans-serif;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.8125rem;  /* 13px */
}
```

- **Size scale:** 72px / 48px / 28px / 16px / 13px
- **Weight usage:** Zen Kaku 900 for hero, 700 for section heads, Work Sans 400 for body, 500 for emphasis
- **Tone:** Contemporary Japanese design studios, tech companies with Japanese aesthetic influence. The geometric clarity of both fonts creates a modern take on Japanese minimalism.

---

## ART DECO

### AD1 -- Geometric Deco

- **Display:** Poiret One (400)
- **Body:** Josefin Sans (300, 400, 300 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Poiret+One&family=Josefin+Sans:ital,wght@0,300;0,400;1,300&display=swap');
```

```css
:root {
  --font-display: 'Poiret One', sans-serif;
  --font-body: 'Josefin Sans', sans-serif;

  --text-display: 4rem;     /* 64px */
  --text-heading: 2.75rem;  /* 44px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}

/* Art Deco label style */
.deco-label {
  font-family: var(--font-body);
  font-weight: 300;
  font-size: var(--text-small);
  text-transform: uppercase;
  letter-spacing: 0.2em;
}
```

- **Size scale:** 64px / 44px / 28px / 16px / 12px
- **Weight usage:** Poiret One 400 for display (single weight, geometric by nature), Josefin Sans 300 for elegant body, 400 for buttons
- **Tone:** Art Deco revival, cocktail bars, luxury events, 1920s-inspired branding. All-caps labels with wide tracking (0.2em) on micro text. Elongated, geometric letterforms.

---

### AD2 -- Refined Deco

- **Display:** Tenor Sans (400)
- **Body:** Raleway (300, 400, 600)

```css
@import url('https://fonts.googleapis.com/css2?family=Tenor+Sans&family=Raleway:ital,wght@0,300;0,400;0,600;1,300&display=swap');
```

```css
:root {
  --font-display: 'Tenor Sans', sans-serif;
  --font-body: 'Raleway', sans-serif;

  --text-display: 4.5rem;   /* 72px */
  --text-heading: 3rem;     /* 48px */
  --text-subhead: 1.75rem;  /* 28px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.75rem;    /* 12px */
}
```

- **Size scale:** 72px / 48px / 28px / 16px / 12px
- **Weight usage:** Tenor Sans 400 for display (elegant single weight), Raleway 300 for body, 400 for nav, 600 for CTAs
- **Tone:** More refined Art Deco than AD1. Gallery openings, fine dining, boutique hotels. Tenor Sans has subtle Didone-era influences while remaining sans-serif.

---

## SOFT / PASTEL

### SP1 -- Dreamy Soft

- **Display:** Gilda Display (400)
- **Body:** Nunito (300, 400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Gilda+Display&family=Nunito:ital,wght@0,300;0,400;0,500;1,300&display=swap');
```

```css
:root {
  --font-display: 'Gilda Display', serif;
  --font-body: 'Nunito', sans-serif;

  --text-display: 3.5rem;   /* 56px */
  --text-heading: 2.5rem;   /* 40px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 56px / 40px / 24px / 16px / 14px
- **Weight usage:** Gilda Display 400 for soft serif headlines, Nunito 300 for airy body, 400 for standard body, 500 for buttons
- **Tone:** Soft, dreamy, approachable. Beauty brands, wellness, pastel-themed sites, wedding planning. The restrained serif + rounded sans creates gentle visual rhythm.

---

### SP2 -- Rounded Comfort

- **Display:** Corben (700)
- **Body:** Poppins (300, 400, 500)

```css
@import url('https://fonts.googleapis.com/css2?family=Corben:wght@700&family=Poppins:ital,wght@0,300;0,400;0,500;1,300&display=swap');
```

```css
:root {
  --font-display: 'Corben', serif;
  --font-body: 'Poppins', sans-serif;

  --text-display: 3rem;     /* 48px */
  --text-heading: 2.25rem;  /* 36px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 48px / 36px / 24px / 16px / 14px
- **Weight usage:** Corben 700 for chunky, friendly headlines, Poppins 300 for light body, 400 for standard text, 500 for interactive elements
- **Tone:** Friendly, cushioned, inviting. Children's brands, cozy apps, casual e-commerce. Corben's thick rounded strokes pair with Poppins's geometric friendliness.

---

## INDUSTRIAL / TECHNICAL

### IN1 -- Heavy Industrial

- **Display:** Black Han Sans (400 -- inherently black weight)
- **Body:** Nanum Gothic (400, 700)

```css
@import url('https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Nanum+Gothic:wght@400;700&display=swap');
```

```css
:root {
  --font-display: 'Black Han Sans', sans-serif;
  --font-body: 'Nanum Gothic', sans-serif;

  --text-display: 5.5rem;   /* 88px */
  --text-heading: 4rem;     /* 64px */
  --text-subhead: 2.5rem;   /* 40px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 88px / 64px / 40px / 16px / 14px
- **Weight usage:** Black Han Sans 400 for maximum impact display (single weight), Nanum Gothic 400 for body, 700 for emphasis
- **Tone:** Heavy machinery, construction, sports brands, streetwear. The extreme weight of Black Han Sans demands large sizes and plenty of surrounding whitespace.

---

### IN2 -- Technical Blueprint

- **Display:** Oswald (700)
- **Body:** Source Code Pro (400, 600)

```css
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Source+Code+Pro:ital,wght@0,400;0,600;1,400&display=swap');
```

```css
:root {
  --font-display: 'Oswald', sans-serif;
  --font-body: 'Source Code Pro', monospace;

  --text-display: 5rem;     /* 80px */
  --text-heading: 3.5rem;   /* 56px */
  --text-subhead: 2rem;     /* 32px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 80px / 56px / 32px / 16px / 14px
- **Weight usage:** Oswald 700 for condensed display headlines, Source Code Pro 400 for body (technical readout aesthetic), 600 for data labels
- **Tone:** Technical blueprints, engineering firms, industrial design portfolios. Oswald's condensed military precision + monospace body = technical documentation feel.

---

## TERMINAL / HACKER

### T1 -- Terminal UI

- **Display:** Share Tech Mono (400)
- **Body:** Anonymous Pro (400, 700, 400 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Anonymous+Pro:ital,wght@0,400;0,700;1,400&display=swap');
```

```css
:root {
  --font-display: 'Share Tech Mono', monospace;
  --font-body: 'Anonymous Pro', monospace;

  --text-display: 3rem;     /* 48px */
  --text-heading: 2rem;     /* 32px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 48px / 32px / 24px / 16px / 14px (tighter scale -- monospace does not need extreme contrast)
- **Weight usage:** Share Tech Mono 400 for display (single weight), Anonymous Pro 400 for body, 700 for emphasis, Italic for comments/annotations
- **Tone:** Full monospace stack. Developer tools, hacker aesthetic, CLI-inspired UIs, retro terminal sites. Pair with scanline overlays and green-on-black themes.

---

### T2 -- Modern Developer

- **Display:** Fira Code (700)
- **Body:** IBM Plex Mono (400, 500, 400 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@700&family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&display=swap');
```

```css
:root {
  --font-display: 'Fira Code', monospace;
  --font-body: 'IBM Plex Mono', monospace;

  --text-display: 2.5rem;   /* 40px */
  --text-heading: 1.75rem;  /* 28px */
  --text-subhead: 1.25rem;  /* 20px */
  --text-body: 0.9375rem;   /* 15px */
  --text-small: 0.8125rem;  /* 13px */
}
```

- **Size scale:** 40px / 28px / 20px / 15px / 13px (compact scale for information density)
- **Weight usage:** Fira Code 700 for bold headings (ligatures enabled for code display), IBM Plex Mono 400 for body, 500 for labels
- **Tone:** Modern developer tools, documentation sites, technical blogs. Fira Code's ligatures add polish to code snippets. IBM Plex Mono's corporate DNA brings professionalism to terminal aesthetics.

---

## WARM HUMANIST

### WH1 -- Classic Humanist

- **Display:** Merriweather (700, 900)
- **Body:** Open Sans (400, 600, 400 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Merriweather:ital,wght@0,700;0,900;1,700&family=Open+Sans:ital,wght@0,400;0,600;1,400&display=swap');
```

```css
:root {
  --font-display: 'Merriweather', serif;
  --font-body: 'Open Sans', sans-serif;

  --text-display: 3rem;     /* 48px */
  --text-heading: 2.25rem;  /* 36px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 48px / 36px / 24px / 16px / 14px
- **Weight usage:** Merriweather 900 for hero, 700 for section heads, Open Sans 400 for body, 600 for emphasis/nav
- **Tone:** Warm, trustworthy, readable. Non-profits, educational platforms, news sites, personal blogs. This is the anti-brutalist pairing: gentle contrast, comfortable reading, nothing shouting.

---

### WH2 -- Friendly Editorial

- **Display:** Bitter (700)
- **Body:** Cabin (400, 500, 400 Italic)

```css
@import url('https://fonts.googleapis.com/css2?family=Bitter:ital,wght@0,700;1,700&family=Cabin:ital,wght@0,400;0,500;1,400&display=swap');
```

```css
:root {
  --font-display: 'Bitter', serif;
  --font-body: 'Cabin', sans-serif;

  --text-display: 3.25rem;  /* 52px */
  --text-heading: 2.5rem;   /* 40px */
  --text-subhead: 1.5rem;   /* 24px */
  --text-body: 1rem;        /* 16px */
  --text-small: 0.875rem;   /* 14px */
}
```

- **Size scale:** 52px / 40px / 24px / 16px / 14px
- **Weight usage:** Bitter 700 for headlines (strong but not aggressive), Cabin 400 for body, 500 for subheads/nav
- **Tone:** Friendly editorial, community platforms, recipe sites, local business. Bitter's slab-serif character adds personality without intimidating. Cabin's humanist curves keep everything approachable.

---

## Usage Guidelines

### Scale Ratio by Tone

| Aesthetic | Display:Body Ratio | Why |
|-----------|-------------------|-----|
| Brutalist | 5:1 to 7:1 | Extreme contrast = visual aggression |
| Luxury Editorial | 4:1 to 5.5:1 | Dramatic but controlled elegance |
| Swiss Modernist | 4.5:1 to 5:1 | Systematic, grid-disciplined |
| Organic/Natural | 3.5:1 to 4:1 | Gentle, approachable |
| Terminal/Hacker | 2.7:1 to 3:1 | Information density over drama |
| Warm Humanist | 3:1 to 3.3:1 | Comfortable reading, minimal tension |

### Award-Winner Typography Patterns

These patterns appear in Awwwards/FWA winners but almost never in AI-generated designs:

- **Dramatic scale contrast:** 180px display + 14px body (12.8:1 ratio) -- AI defaults to 64px/16px (4:1)
- **Weight mixing within single line:** Ultra-light (100) word + Black (900) word in same headline
- **Variable font motion:** Font weight animates from 100 to 900 on scroll/hover via `font-variation-settings`
- **Tracked-out uppercase micro-labels:** `letter-spacing: 0.3em` on 10px caps for section markers
- **Serif + monospace in same UI:** Editorial serif headlines with terminal mono for data/code elements

### Loading Performance

Always use `display=swap` in Google Fonts URLs. For pages loading 2+ font families:

```html
<!-- Preconnect for faster loading -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
```

Load only the weights you actually use. Every unused weight adds ~20-40KB to page load.
