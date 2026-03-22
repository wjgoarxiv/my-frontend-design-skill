# Background Textures Reference

Copy-paste-ready CSS background texture recipes. Each is self-contained, production-quality, and designed to replace flat `#ffffff` or `bg-gray-50` backgrounds with atmospheric depth.

---

## 1. SVG Noise Grain

Organic film-grain texture using inline SVG `feTurbulence` filter. No external assets required. Adjustable frequency and octaves control grain density.

**Tone match:** Editorial, luxury, photography portfolios, warm brands. Adds analog texture to digital surfaces.

**Usage notes:** Apply to any container. The `::after` pseudo-element overlays the grain without affecting child content. Adjust `baseFrequency` (higher = finer grain) and `opacity` in the SVG (lower = subtler).

```css
/* SVG Noise Grain -- pseudo-element overlay */
.grain {
  position: relative;
  isolation: isolate; /* contain blend mode */
}

.grain::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
  opacity: 0.4;
  mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='grain'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.65' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23grain)' opacity='0.05'/%3E%3C/svg%3E");
}

/* --- Variations --- */

/* Fine grain (subtle, for light backgrounds) */
.grain-fine::after {
  opacity: 0.25;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='grain'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23grain)' opacity='0.04'/%3E%3C/svg%3E");
}

/* Coarse grain (dramatic, for dark backgrounds) */
.grain-coarse::after {
  opacity: 0.5;
  mix-blend-mode: soft-light;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='grain'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.45' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23grain)' opacity='0.08'/%3E%3C/svg%3E");
}
```

**Parameter reference:**

| Parameter | Effect | Range |
|-----------|--------|-------|
| `baseFrequency` | Grain density. Higher = finer dots. | 0.4 (coarse) -- 0.9 (fine) |
| `numOctaves` | Noise complexity. Higher = more detail layers. | 2 (simple) -- 5 (complex) |
| `opacity` (SVG rect) | Base noise visibility before CSS opacity. | 0.03 -- 0.10 |
| `opacity` (CSS) | Overall overlay intensity. | 0.2 (subtle) -- 0.6 (dramatic) |
| `mix-blend-mode` | How grain interacts with background. | `multiply` (darken), `soft-light` (contrast), `overlay` (vivid) |

---

## 2. CSS Gradient Mesh

Multi-point radial gradient overlaps creating organic, painterly backgrounds. Three named variations with distinct moods. No images, pure CSS.

**Tone match:** Creative agencies, product pages, hero sections, anywhere a flat solid color feels lifeless.

**Usage notes:** Gradient meshes work best on large surfaces (hero, full-page background). Pair with a noise grain overlay for extra depth. The animated variant adds slow movement for hero sections.

### Aurora (cool tones, northern lights feel)

```css
.mesh-aurora {
  background-color: #0D1117;
  background-image:
    radial-gradient(ellipse at 15% 80%,  rgba(88, 166, 255, 0.25) 0%, transparent 50%),
    radial-gradient(ellipse at 60% 10%,  rgba(139, 92, 246, 0.20) 0%, transparent 50%),
    radial-gradient(ellipse at 85% 70%,  rgba(52, 211, 153, 0.18) 0%, transparent 50%),
    radial-gradient(ellipse at 40% 50%,  rgba(59, 130, 246, 0.12) 0%, transparent 60%);
}
/* Tone: Developer tools, dark hero sections, tech products */
```

### Sunset (warm tones, golden hour atmosphere)

```css
.mesh-sunset {
  background-color: #FEFAF3;
  background-image:
    radial-gradient(ellipse at 20% 20%,  rgba(201, 106, 74, 0.20) 0%, transparent 50%),
    radial-gradient(ellipse at 75% 15%,  rgba(212, 118, 42, 0.15) 0%, transparent 50%),
    radial-gradient(ellipse at 50% 80%,  rgba(155, 174, 156, 0.18) 0%, transparent 50%),
    radial-gradient(ellipse at 90% 60%,  rgba(201, 168, 76, 0.12) 0%, transparent 50%);
}
/* Tone: Lifestyle, food, wellness, warm editorial */
```

### Ocean (cool blue-green, deep water depth)

```css
.mesh-ocean {
  background-color: #0F1B2D;
  background-image:
    radial-gradient(ellipse at 30% 20%,  rgba(14, 165, 233, 0.22) 0%, transparent 50%),
    radial-gradient(ellipse at 70% 70%,  rgba(52, 211, 153, 0.18) 0%, transparent 50%),
    radial-gradient(ellipse at 10% 80%,  rgba(21, 88, 219, 0.15) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 30%,  rgba(6, 182, 212, 0.12) 0%, transparent 60%),
    radial-gradient(ellipse at 50% 50%,  rgba(30, 58, 95, 0.20) 0%, transparent 70%);
}
/* Tone: Fintech, maritime, SaaS with depth */
```

### Animated variant (slow-moving mesh for hero sections)

```css
.mesh-animated {
  background-color: #F6F1E7;
  background-image:
    radial-gradient(ellipse at 20% 20%, rgba(201, 106, 74, 0.20) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 10%, rgba(27, 43, 75, 0.13) 0%, transparent 50%),
    radial-gradient(ellipse at 60% 80%, rgba(155, 174, 156, 0.20) 0%, transparent 50%),
    radial-gradient(ellipse at 10% 70%, rgba(201, 168, 76, 0.13) 0%, transparent 50%);
  background-size: 150% 150%;
  animation: meshDrift 25s ease-in-out infinite alternate;
}

@keyframes meshDrift {
  0%   { background-position: 0% 0%,   100% 0%,  100% 100%, 0% 100%; }
  33%  { background-position: 20% 10%, 80% 20%,  90% 80%,   10% 70%; }
  66%  { background-position: 10% 20%, 90% 10%,  80% 90%,   20% 60%; }
  100% { background-position: 0% 0%,   100% 0%,  100% 100%, 0% 100%; }
}
```

---

## 3. Dot Grid

CSS-only repeating dot pattern using `radial-gradient`. Clean, technical feel. Customizable via CSS custom properties.

**Tone match:** Technical tools, developer products, wireframe aesthetics, minimal dashboards, blueprint feel.

**Usage notes:** Works on both light and dark backgrounds. Adjust `--dot-space` for density and `--dot-size` for prominence. Combine with a solid background color set via `background-color`.

```css
.dot-grid {
  --dot-color: rgba(17, 17, 17, 0.06);
  --dot-size: 1.5px;
  --dot-space: 24px;

  background-color: var(--color-bg, #FAFAFA);
  background-image:
    radial-gradient(circle, var(--dot-color) var(--dot-size), transparent var(--dot-size));
  background-size: var(--dot-space) var(--dot-space);
  background-position: center center;
}

/* Dark variant */
.dot-grid-dark {
  --dot-color: rgba(255, 255, 255, 0.08);
  background-color: #0D1117;
}

/* Dense variant (engineering paper feel) */
.dot-grid-dense {
  --dot-space: 16px;
  --dot-size: 1px;
  --dot-color: rgba(17, 17, 17, 0.08);
}

/* Sparse variant (subtle, for content-heavy pages) */
.dot-grid-sparse {
  --dot-space: 40px;
  --dot-size: 1px;
  --dot-color: rgba(17, 17, 17, 0.04);
}
```

---

## 4. Line Grid

CSS-only grid lines using `linear-gradient` repeat. Evokes graph paper, architectural drawings, technical precision.

**Tone match:** Architecture, engineering, data-heavy interfaces, fintech, technical documentation.

**Usage notes:** The default produces both horizontal and vertical lines. Use `grid-lines-h` or `grid-lines-v` for single-axis variants. Combine with dot grid for a "blueprint" effect.

```css
.grid-lines {
  --line-color: rgba(0, 0, 0, 0.04);
  --line-width: 1px;
  --grid-size: 40px;

  background-color: var(--color-bg, #FAFAFA);
  background-image:
    linear-gradient(var(--line-color) var(--line-width), transparent var(--line-width)),
    linear-gradient(90deg, var(--line-color) var(--line-width), transparent var(--line-width));
  background-size: var(--grid-size) var(--grid-size);
}

/* Dark variant */
.grid-lines-dark {
  --line-color: rgba(255, 255, 255, 0.06);
  background-color: #0D1117;
}

/* Horizontal only */
.grid-lines-h {
  --line-color: rgba(0, 0, 0, 0.04);
  --line-width: 1px;
  --grid-size: 40px;

  background-color: var(--color-bg, #FAFAFA);
  background-image:
    linear-gradient(var(--line-color) var(--line-width), transparent var(--line-width));
  background-size: 100% var(--grid-size);
}

/* Vertical only */
.grid-lines-v {
  --line-color: rgba(0, 0, 0, 0.04);
  --line-width: 1px;
  --grid-size: 40px;

  background-color: var(--color-bg, #FAFAFA);
  background-image:
    linear-gradient(90deg, var(--line-color) var(--line-width), transparent var(--line-width));
  background-size: var(--grid-size) 100%;
}

/* Major + minor grid (blueprint) */
.grid-lines-blueprint {
  --major-color: rgba(21, 88, 219, 0.12);
  --minor-color: rgba(21, 88, 219, 0.05);

  background-color: #F0F4F8;
  background-image:
    linear-gradient(var(--major-color) 1px, transparent 1px),
    linear-gradient(90deg, var(--major-color) 1px, transparent 1px),
    linear-gradient(var(--minor-color) 1px, transparent 1px),
    linear-gradient(90deg, var(--minor-color) 1px, transparent 1px);
  background-size:
    80px 80px,
    80px 80px,
    20px 20px,
    20px 20px;
}
```

---

## 5. Cross-Hatch

CSS-only using overlapping `linear-gradient` at angles. Creates a hand-drawn or etched texture.

**Tone match:** Artisanal brands, craft products, editorial, illustration-forward sites, sketchbook aesthetic.

**Usage notes:** The angle of the gradients controls the hatch direction. The subtle version is appropriate for body backgrounds; the bold version works for accent sections or cards.

```css
/* Subtle cross-hatch (for backgrounds) */
.cross-hatch {
  background-color: var(--color-bg, #F6F1E7);
  background-image:
    repeating-linear-gradient(
      45deg,
      transparent,
      transparent 10px,
      rgba(0, 0, 0, 0.02) 10px,
      rgba(0, 0, 0, 0.02) 11px
    ),
    repeating-linear-gradient(
      -45deg,
      transparent,
      transparent 10px,
      rgba(0, 0, 0, 0.02) 10px,
      rgba(0, 0, 0, 0.02) 11px
    );
}

/* Bold cross-hatch (for accent areas) */
.cross-hatch-bold {
  background-color: var(--color-bg, #F4F0E8);
  background-image:
    repeating-linear-gradient(
      45deg,
      transparent,
      transparent 8px,
      rgba(0, 0, 0, 0.05) 8px,
      rgba(0, 0, 0, 0.05) 9px
    ),
    repeating-linear-gradient(
      -45deg,
      transparent,
      transparent 8px,
      rgba(0, 0, 0, 0.05) 8px,
      rgba(0, 0, 0, 0.05) 9px
    );
}

/* Dark variant */
.cross-hatch-dark {
  background-color: #111;
  background-image:
    repeating-linear-gradient(
      45deg,
      transparent,
      transparent 10px,
      rgba(255, 255, 255, 0.03) 10px,
      rgba(255, 255, 255, 0.03) 11px
    ),
    repeating-linear-gradient(
      -45deg,
      transparent,
      transparent 10px,
      rgba(255, 255, 255, 0.03) 10px,
      rgba(255, 255, 255, 0.03) 11px
    );
}

/* Tight diagonal stripes (single direction, neo-brutalist) */
.diagonal-stripes {
  background-color: var(--color-bg, #F5F500);
  background-image:
    repeating-linear-gradient(
      -45deg,
      transparent 0px,
      transparent 12px,
      rgba(0, 0, 0, 0.06) 12px,
      rgba(0, 0, 0, 0.06) 14px
    );
}
```

---

## 6. Film Grain Overlay

CSS pseudo-element technique for a photographic film grain effect. Uses the same SVG noise as recipe 1 but tuned specifically for hero images and full-bleed photography.

**Tone match:** Photography portfolios, cinematic sites, editorial long-reads, any page with prominent imagery.

**Usage notes:** Apply `.film-grain` to any container with a background image. The grain overlays the image, adding analog warmth. The slight desaturation and contrast adjustment via `filter` enhance the effect. The animated variant adds a subtle shifting grain for video-like feel.

```css
/* Static film grain over images */
.film-grain {
  position: relative;
  overflow: hidden;
}

.film-grain > img,
.film-grain > video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: contrast(1.05) saturate(0.9);
}

.film-grain::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 2;
  pointer-events: none;
  mix-blend-mode: overlay;
  opacity: 0.35;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='400'%3E%3Cfilter id='film'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.7' numOctaves='4' seed='1' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23film)' opacity='0.06'/%3E%3C/svg%3E");
}

/* Optional: warm color tint layer */
.film-grain::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
  background: linear-gradient(
    to bottom,
    rgba(201, 168, 76, 0.08) 0%,
    rgba(139, 62, 42, 0.06) 100%
  );
}

/* Animated grain (shifting noise for cinematic hero) */
.film-grain-animated::after {
  animation: grainShift 0.8s steps(4) infinite;
}

@keyframes grainShift {
  0%   { transform: translate(0, 0); }
  25%  { transform: translate(-2%, -1%); }
  50%  { transform: translate(1%, 2%); }
  75%  { transform: translate(-1%, -2%); }
  100% { transform: translate(2%, 1%); }
}
```

---

## 7. Glassmorphism Done Right

Not the cliched `backdrop-blur-md bg-white/30` that AI defaults to. This version prioritizes readability with proper contrast ratios, subtle borders, and intentional layering.

**Tone match:** Modern dashboards, overlay panels, notification cards, floating UI elements. Use sparingly -- one or two glass elements per page, not the entire UI.

**Usage notes:** Glassmorphism requires a visually complex background behind it to be effective. On a flat white page, it looks like nothing. Place glass elements over gradient meshes, images, or colored sections. Always verify text contrast meets WCAG AA (4.5:1 for body text).

```css
/* Base glass panel -- light mode */
.glass {
  background: rgba(255, 255, 255, 0.72);
  backdrop-filter: blur(16px) saturate(1.2);
  -webkit-backdrop-filter: blur(16px) saturate(1.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 12px;
  box-shadow:
    0 4px 24px rgba(0, 0, 0, 0.06),
    inset 0 1px 0 rgba(255, 255, 255, 0.5);
}

/* Dark glass panel */
.glass-dark {
  background: rgba(17, 17, 17, 0.65);
  backdrop-filter: blur(20px) saturate(1.3);
  -webkit-backdrop-filter: blur(20px) saturate(1.3);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.3),
    inset 0 1px 0 rgba(255, 255, 255, 0.05);
  color: #EEEEEE;
}

/* Tinted glass (warm) */
.glass-warm {
  background: rgba(246, 241, 231, 0.7);
  backdrop-filter: blur(16px) saturate(1.1);
  -webkit-backdrop-filter: blur(16px) saturate(1.1);
  border: 1px solid rgba(201, 168, 76, 0.15);
  border-radius: 12px;
  box-shadow:
    0 4px 20px rgba(44, 36, 24, 0.08),
    inset 0 1px 0 rgba(255, 255, 255, 0.4);
}

/* Glass navbar (the ONE place glassmorphism is acceptable as nav) */
.glass-nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  padding: 0 clamp(20px, 4vw, 40px);
  height: 64px;
  display: flex;
  align-items: center;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(12px) saturate(1.2);
  -webkit-backdrop-filter: blur(12px) saturate(1.2);
  border-bottom: 1px solid rgba(0, 0, 0, 0.06);
  /* NOTE: Only use glass nav when the page scrolls over
     a visually complex hero. On plain pages, use a solid nav. */
}
```

### Contrast checklist for glassmorphism

Before using glass elements, verify:

| Check | Requirement |
|-------|-------------|
| Text on glass | >= 4.5:1 contrast ratio against the WORST-CASE background showing through |
| Background behind glass | Must be visually complex (gradient, image, mesh) -- not flat white |
| Number of glass elements | 1-2 per page maximum. Glass everywhere = visual noise |
| Fallback | `@supports not (backdrop-filter: blur(1px)) { .glass { background: rgba(255,255,255,0.95); } }` |
| Borders | Always include a subtle border. Without it, glass panels lose their edge definition |

```css
/* Fallback for browsers without backdrop-filter */
@supports not (backdrop-filter: blur(1px)) {
  .glass {
    background: rgba(255, 255, 255, 0.95);
  }
  .glass-dark {
    background: rgba(17, 17, 17, 0.95);
  }
}
```

---

## Combining Textures

Textures work best in combination. Here are three production-ready combinations:

### Warm Editorial (grain + mesh)

```css
.bg-warm-editorial {
  position: relative;
  isolation: isolate;
  /* Gradient mesh base */
  background-color: #F6F1E7;
  background-image:
    radial-gradient(ellipse at 20% 20%, rgba(201, 106, 74, 0.15) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 80%, rgba(155, 174, 156, 0.12) 0%, transparent 50%);
}
/* Add grain overlay */
.bg-warm-editorial::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
  opacity: 0.3;
  mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.7' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.05'/%3E%3C/svg%3E");
}
```

### Technical Dark (dot grid + glass panels)

```css
.bg-technical-dark {
  --dot-color: rgba(255, 255, 255, 0.06);
  --dot-size: 1px;
  --dot-space: 24px;

  background-color: #0D1117;
  background-image:
    radial-gradient(circle, var(--dot-color) var(--dot-size), transparent var(--dot-size));
  background-size: var(--dot-space) var(--dot-space);
}
/* Use .glass-dark for panels floating over this background */
```

### Blueprint (line grid + blue tint)

```css
.bg-blueprint {
  background-color: #F0F4F8;
  background-image:
    linear-gradient(rgba(21, 88, 219, 0.08) 1px, transparent 1px),
    linear-gradient(90deg, rgba(21, 88, 219, 0.08) 1px, transparent 1px),
    linear-gradient(rgba(21, 88, 219, 0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(21, 88, 219, 0.03) 1px, transparent 1px);
  background-size:
    80px 80px,
    80px 80px,
    20px 20px,
    20px 20px;
}
```
