# Anti-Slop Checklist: 20-Point Frontend Design Quality Rubric

Self-apply this rubric before presenting any frontend output. Each point scores 1. Be honest -- the rubric exists to catch the statistical median, not to punish you.

---

## Typography (5 points)

### 1. Display font is NOT on the blacklist

**Blacklisted fonts:** Inter, Roboto, Arial, Poppins, Space Grotesk, Montserrat, Open Sans, DM Sans, Plus Jakarta Sans, Nunito Sans, Lato, system-ui / -apple-system

- **PASS:** Using Syne, Fraunces, Cormorant Garamond, Bebas Neue, Libre Baskerville, Spectral, Barlow Condensed, or any typeface chosen for its character -- not its safety.
- **FAIL:** `font-family: 'Inter', sans-serif` on the hero heading with no brand justification.
- **Fix:** Replace with a display font that has personality. Consult `font-pairings.md` for pairings by aesthetic tone. If the user explicitly requested a blacklisted font, note the override and proceed.

### 2. Font pairing has contrast (display vs body are distinct families)

- **PASS:** Cormorant Garamond (serif, display) + DM Sans (sans-serif, body). Two typeface families with visible structural contrast.
- **FAIL:** Inter for headings and Inter for body. Or DM Sans everywhere. Single-family stacks with no typographic tension.
- **Fix:** Pair across structural categories: serif + sans, grotesque + humanist, condensed display + regular body. Weight differences within one family do not count as a pairing.

### 3. Size scale has drama (largest heading is 3x+ body size)

- **PASS:** Hero heading at 72px with body text at 16px (4.5:1 ratio). Award-winning sites often reach 10:1+ (e.g., 160px display / 16px body).
- **FAIL:** Largest heading `text-3xl` (30px) with body at `text-base` (16px) -- a 1.875:1 ratio. All text sizes feel similar. No dramatic hierarchy.
- **Fix:** Set body size first (typically 16-18px). Then set hero heading to minimum 48px, ideally 64-96px+. Use `clamp()` for fluid scaling: `font-size: clamp(48px, 7vw, 96px)`.

### 4. Weight usage is intentional (not all regular or all bold)

- **PASS:** Hero at weight 800, subheading at 300 (light), body at 400, emphasis at 600, micro-labels at 500 uppercase tracked. Three or more distinct weights serving distinct roles.
- **FAIL:** Everything set to `font-weight: 400` or everything at `700`. Uniform weight across the page.
- **Fix:** Assign weights by role: display (700-900), subheading (300-400 for contrast), body (400), emphasis (600), captions (500). Weight mixing within a single headline (e.g., one light word + one black word) is a strong human signal.

### 5. Typography creates hierarchy visible at 50% zoom

- **PASS:** Zoom browser to 50%. Three distinct levels of text are still clearly distinguishable -- a large heading, medium subtext, and small body. The page has visual rhythm.
- **FAIL:** At 50% zoom the page looks like a uniform block of similarly-sized text. No element dominates visually.
- **Fix:** Increase contrast between levels. If heading is 32px and body is 16px, push heading to 56px+. Add a tracked uppercase micro-label (10-12px, `letter-spacing: 0.2em`) as a third hierarchy tier.

---

## Color (4 points)

### 6. Primary palette is NOT on the blacklist

**Blacklisted hex codes (as primary accent):** `#6366f1` (indigo-500), `#4f46e5` (indigo-600), `#8b5cf6` (violet-500), `#7c3aed` (violet-600), `#a855f7` (purple-500), `#3b82f6` (blue-500), `#2563eb` (blue-600), `#ec4899` (pink-500)

**Blacklisted gradients:** `from-purple-600 to-blue-600`, `from-indigo-500 to-purple-600`, `from-blue-500 to-indigo-600`, `from-violet-600 to-indigo-600`, pink-to-purple-to-blue "startup gradient"

- **PASS:** Terracotta `#C96A4A`, deep navy `#1B2B4B`, moss green `#4A7C59`, muted gold `#C9A84C`, burnt sienna `#9B4519`, electric lime `#BAFF39` -- colors with personality and brand intent.
- **FAIL:** `bg-indigo-500` as the primary button color. The purple-to-blue gradient on the CTA. Any Tailwind default color used verbatim without brand justification.
- **Fix:** Choose a palette from `color-palettes.md` or derive one from the brand's domain. Earth tones, warm neutrals, unexpected accent combinations (muted mauve + electric chartreuse) all read as human-designed.

### 7. One dominant color with one sharp accent

- **PASS:** Page is primarily warm cream `#F6F1E7` with terracotta `#C96A4A` used sparingly on CTAs and key highlights. Clear color hierarchy: 60% background, 30% neutral text/surface, 10% accent.
- **FAIL:** Four equally prominent colors competing for attention. Or an entirely monochrome page with no accent. Or timid use of color where the accent is barely distinguishable from the neutral.
- **Fix:** Apply the 60-30-10 rule. Pick one dominant (background), one secondary (text/surface), one accent (interactive + emphasis). The accent should feel like a strategic decision, not a random pick.

### 8. CSS custom properties define the color system

- **PASS:** Colors declared as `--color-bg`, `--color-surface`, `--color-text`, `--color-accent`, `--color-accent-alt` in `:root {}`. All usage references these variables.
- **FAIL:** Hard-coded `bg-[#6366f1]` or `text-[#334155]` scattered through markup. Tailwind arbitrary values used inconsistently. No single source of truth for the color system.
- **Fix:** Define all colors as CSS custom properties in `:root`. Reference via `var(--color-accent)`. This enables theming, dark mode, and signals intentional color architecture.

### 9. Background has depth

- **PASS:** Background uses a gradient mesh (multiple overlapping `radial-gradient`), a noise/grain texture overlay (`feTurbulence` SVG), a warm tinted surface (`#F6F1E7` instead of `#ffffff`), or a subtle dot/line grid pattern.
- **FAIL:** Flat `#ffffff` background. Or alternating `bg-white` / `bg-gray-50` sections creating lifeless banding. The Tailwind default "white page with light gray sections" pattern.
- **Fix:** Apply a texture from `background-textures.md`. Even a subtle warm tint (`#FEFAF3` instead of `#fff`) or a low-opacity noise overlay transforms the feel. Backgrounds should have atmospheric presence.

---

## Layout (4 points)

### 10. NOT a symmetric 3-column card grid

- **PASS:** Content arranged in an asymmetric 7/5 column split, a single-column narrative with pull-quotes bleeding into gutters, a 2/10 sidebar+content split, or any layout with intentional visual weight imbalance.
- **FAIL:** `grid grid-cols-3 gap-8` as the primary content layout for features, testimonials, or cards. Three equal columns with centered text in each. The universal AI feature grid.
- **Fix:** Consult `layout-patterns.md`. Use editorial long-scroll, asymmetric grid, or sticky scroll storytelling. If three items must be shown, vary their sizes (one large + two small) or use a staggered layout.

### 11. Has at least one grid-breaking element

- **PASS:** A pull-quote with `margin-left: -120px` bleeding into the gutter. An image with negative margins extending past the container. A decorative number at `font-size: 400px; opacity: 0.08` positioned behind content. A section with a diagonal `clip-path` edge.
- **FAIL:** Every element contained neatly within grid boundaries. Nothing overlaps, bleeds, or breaks the expected bounding box. Pixel-perfect alignment everywhere.
- **Fix:** Add one element that intentionally breaks the grid: a full-bleed image (`margin: 0 calc(-50vw + 50%)`), an overlapping element (`position: relative; margin-top: -60px`), or a large background decorative element. This is the "one weird thing" that signals human design intent.

### 12. Each section has ONE job

- **PASS:** Hero section: one headline, one supporting sentence, one CTA. Feature section: one concept with supporting details. Each section can be described in a single short phrase.
- **FAIL:** A section that contains a headline, three feature cards, a testimonial, AND a CTA. Sections that try to do multiple things because the template demanded it.
- **Fix:** If a section does more than one thing, split it. Whitespace between sections is free. Each section should answer one question for the visitor.

### 13. Cards used only for interactive/repeated content

- **PASS:** Cards wrapping individual items in a transaction list, product catalog, or team member directory -- genuinely repeated, interactive data.
- **FAIL:** Every content block wrapped in `rounded-xl shadow-lg p-6 bg-white`. Static text content in cards. Feature descriptions in cards. Testimonials in cards. Everything in cards.
- **Fix:** Remove the card wrapper from static content. Let text breathe on the page surface. Reserve `border-radius` + `box-shadow` + `padding` + `background` for genuinely interactive elements or data items in a list.

---

## Motion (3 points)

### 14. Has 2-3 intentional motions (not fade-in-up on everything)

- **PASS:** Hero text uses a staggered word entrance (80ms per word, expo-out easing). A scroll-linked clip-path reveal on the feature section. A magnetic hover effect on the primary CTA. Three distinct, purposeful animations.
- **FAIL:** `opacity: 0; transform: translateY(16px)` applied via IntersectionObserver to every single element on the page. Same animation, same timing, same easing. Rhythm-less, numbing scroll.
- **Fix:** Pick 2-3 moments that deserve motion. The hero entrance, one scroll reveal, and one interactive hover. Each should use different technique: staggered text, clip-path, scale, or variable font weight change. Vary easing curves (use `cubic-bezier(0.16, 1, 0.3, 1)` expo-out, not `ease-in-out` on everything).

### 15. Hero has a distinctive entrance

- **PASS:** Hero text splits into individual words that stagger in from below with 80ms delay and expo-out easing. Or hero image reveals via `clip-path: inset()` animation. Or headline font-weight animates from 100 to 900 using variable font settings.
- **FAIL:** Hero text just appears (no animation). Or hero fades in with a generic `opacity 0 -> 1, translateY 20px -> 0`. The standard AI entrance.
- **Fix:** Choose one hero entrance technique: staggered word/character animation, clip-path wipe reveal, scale-from-center, or split-screen slide. The hero is the first impression -- it should not be generic.

### 16. At least one scroll-linked or hover effect

- **PASS:** A progress bar that fills based on scroll position (`animation-timeline: scroll()`). A magnetic button that follows the cursor within 80px radius. An image that scales on card hover with a text overlay that translates in. A parallax background layer at 0.3x scroll speed.
- **FAIL:** Only `hover:shadow-xl hover:-translate-y-1` on cards. No scroll interaction beyond basic reveal. Nothing surprises or rewards interaction.
- **Fix:** Add one: a CSS scroll-driven progress bar, a magnetic button effect (JS, ~15 lines), a parallax layer, or a variable font weight change on hover. These small touches signal craft.

---

## Copy (2 points)

### 17. No blacklisted phrases

**Blacklisted (instant AI detection):** "Revolutionize your workflow", "Seamlessly integrate", "Unlock the power of", "Transform the way you", "Supercharge your", "Take X to the next level", "Everything you need to", "Enterprise-grade", "Cutting-edge", "Streamline your", "Say goodbye to", "Empower your team", "Scale with confidence", "The future of [industry]", "Designed with you in mind", "AI-powered", "Works like magic", "10x your", "Purpose-built for"

**Blacklisted single words:** seamless, leverage, cutting-edge, robust, scalable, empower, game-changer, next-level, delve, holistic, innovative, state-of-the-art, frictionless, synergy, disrupt

- **PASS:** Zero instances of any blacklisted phrase or word in the entire output. Copy uses specific, concrete language.
- **FAIL:** "Seamlessly integrate with your existing tools" in the features section. "Revolutionize" anywhere. Any word from the single-word blacklist.
- **Fix:** Replace generic claims with specific ones. "Seamlessly integrate" becomes "Connects to Slack, Linear, and GitHub in under 2 minutes." "Enterprise-grade security" becomes "SOC 2 Type II certified, data encrypted at rest with AES-256." Specificity kills slop.

### 18. Headlines carry specific meaning

- **PASS:** "Track every deploy from commit to production in one timeline" -- describes a specific capability. "Cut code review time from 4 hours to 20 minutes" -- makes a measurable claim.
- **FAIL:** "The smarter way to build" -- could describe any product in any industry. "Unlock your potential" -- meaningless. Headlines that pass the "swap test" (replace with competitor's name and it still works) are too generic.
- **Fix:** Apply the swap test: if the headline works for a dental practice AND a fintech startup, it is too vague. Headlines should contain at least one noun specific to the product's domain and one verb specific to the user's action.

---

## Overall Impression (2 points)

### 19. Design has a nameable aesthetic direction

- **PASS:** The design can be described in 2-3 words: "luxury editorial", "brutalist minimal", "warm organic", "neon terminal", "earthy artisanal", "nordic technical". The aesthetic is coherent and intentional.
- **FAIL:** The best description is "clean modern", "professional", or "minimal" -- words so generic they describe nothing. The design has no personality axis.
- **Fix:** Before writing code, declare the aesthetic direction: "[adjective] [noun]" -- e.g., "industrial warmth", "editorial luxury", "playful memphis". Every design decision (font, color, layout, motion) should serve this declared direction. If you cannot name it, the design lacks identity.

### 20. Portfolio-worthy

- **PASS:** A human designer would consider including this in their portfolio. It has at least one element that demonstrates craft: an unexpected color choice, a distinctive interaction, a typographic treatment that shows care. It does not look like a template.
- **FAIL:** It looks like a v0.dev output, a Tailwind UI template, or a generic SaaS landing page. Side-by-side with 5 other AI-generated sites, it would be indistinguishable. A professional designer would scroll past it.
- **Fix:** This is a judgment call. If the design fails this test, identify the single most generic element and replace it with something distinctive. Often, fixing the font pairing + one grid-breaking element + one non-default color is enough to cross the threshold.

---

## Scoring Guide

| Score | Verdict | Action |
|-------|---------|--------|
| **18-20** | Ship it. | Design passes quality bar. Minor polish only. |
| **14-17** | Iterate on weak areas. | Identify failing points, fix them specifically. Do not start over. |
| **10-13** | Significant rework needed. | Multiple categories failing. Re-evaluate aesthetic direction, then fix systematically. |
| **< 10** | Start over with a different tone. | The design is statistically average. Declare a new aesthetic direction and rebuild from the typography outward. |

---

## How to Use This Checklist

1. **Before generating:** Declare an aesthetic direction (point 19) and select font pairing + color palette from reference files.
2. **During generation:** Check points 1, 6, 10, 17 as hard constraints -- these are binary pass/fail.
3. **After generating:** Run the full 20-point audit. Score honestly. Fix failures before presenting.
4. **If score < 14:** Do not present. Fix or restart.

The goal is not perfection on every point. The goal is to never produce output that a professional designer would identify as AI-generated within 0.5 seconds of viewing.
