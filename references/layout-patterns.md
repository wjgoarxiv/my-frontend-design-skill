# Layout Patterns Reference

Copy-paste-ready CSS Grid layouts for landing pages and dashboards. Each includes an ASCII wireframe, working CSS, HTML structure, usage guidance, and what makes it non-generic.

---

## Landing Page Layouts

---

### 1. Editorial Long-Scroll

Asymmetric 7/5 columns alternating with full-width sections. The editorial magazine approach -- content-driven pacing with intentional visual weight shifts.

**When to use:** Long-form product stories, case studies, brand narratives, portfolio pieces, agency sites.

**What makes it non-generic:** Alternating column ratios (7/5 then 5/7) create a reading rhythm that fights the monotony of centered symmetric layouts. Pull-quotes in the margin add typographic texture. Full-bleed images break the grid cadence.

```
+-------------------------------------------------+
|  LOGO                              NAV  NAV  NAV |
+------------------+------------------------------+
|                  |                               |
|  HERO IMAGE      |  LARGE HEADLINE               |
|  (7/12 cols)     |  (5/12 cols, vertically ctr)  |
|                  |  Subtext 18px                 |
|                  |  -- CTA Button                |
+------------------+------------------------------+
|  < section marker (tracked caps, 12px)          |
+---------------------+---------------------------+
|  Body text           |  Pull quote in margin     |
|  (8/12 cols)         |  (4/12, italic, 32px)     |
|  Long paragraph      |                           |
+---------------------+---------------------------+
|  FULL-BLEED IMAGE (100vw, negative margins)      |
+-------------------------------------------------+
|                               |  Body text       |
|  LARGE VISUAL                 |  (5/12 cols)     |
|  (7/12 cols)                  |  Paragraph...    |
+-------------------------------------------------+
```

```html
<article class="layout-editorial">
  <header class="editorial-nav"><!-- logo + nav --></header>

  <section class="editorial-hero">
    <div class="hero-image"><img src="..." alt="..." /></div>
    <div class="hero-text">
      <span class="section-marker">01 -- Introduction</span>
      <h1>Headline</h1>
      <p>Supporting text</p>
      <a href="#" class="cta">Call to action</a>
    </div>
  </section>

  <section class="editorial-body">
    <div class="body-text"><p>Long-form body content...</p></div>
    <blockquote class="pull-quote">"Pull quote text here"</blockquote>
  </section>

  <figure class="full-bleed">
    <img src="..." alt="..." />
    <figcaption>Caption text, 13px, tracked</figcaption>
  </figure>

  <section class="editorial-body editorial-body--reversed">
    <div class="body-visual"><img src="..." alt="..." /></div>
    <div class="body-text"><p>More content...</p></div>
  </section>
</article>
```

```css
.layout-editorial {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: 0 clamp(16px, 2vw, 32px);
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 clamp(20px, 4vw, 60px);
}

/* Hero: image 7 cols, text 5 cols */
.editorial-hero {
  grid-column: 1 / -1;
  display: grid;
  grid-template-columns: 7fr 5fr;
  gap: clamp(24px, 3vw, 48px);
  min-height: 90vh;
  align-items: center;
}
.hero-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.hero-text {
  padding-left: clamp(24px, 3vw, 48px);
}
.section-marker {
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.25em;
  font-weight: 500;
  opacity: 0.6;
  display: block;
  margin-bottom: 24px;
}

/* Body: text 8 cols, pull-quote 4 cols */
.editorial-body {
  grid-column: 1 / -1;
  display: grid;
  grid-template-columns: 8fr 4fr;
  gap: clamp(32px, 4vw, 64px);
  padding: clamp(80px, 10vw, 160px) 0;
}
.pull-quote {
  align-self: start;
  margin-top: 80px;
  font-size: clamp(24px, 2.5vw, 32px);
  line-height: 1.4;
  font-style: italic;
  color: var(--color-accent);
  border-left: 3px solid var(--color-accent);
  padding-left: 24px;
}

/* Reversed body: visual 7 cols, text 5 cols */
.editorial-body--reversed {
  grid-template-columns: 7fr 5fr;
}

/* Full-bleed image breaks out of container */
.full-bleed {
  grid-column: 1 / -1;
  margin-left: calc(-1 * clamp(20px, 4vw, 60px));
  margin-right: calc(-1 * clamp(20px, 4vw, 60px));
  width: calc(100% + 2 * clamp(20px, 4vw, 60px));
}
.full-bleed img {
  width: 100%;
  height: clamp(300px, 50vw, 600px);
  object-fit: cover;
}
.full-bleed figcaption {
  font-size: 13px;
  letter-spacing: 0.1em;
  padding: 12px clamp(20px, 4vw, 60px);
  opacity: 0.6;
}

@media (max-width: 768px) {
  .editorial-hero,
  .editorial-body,
  .editorial-body--reversed {
    grid-template-columns: 1fr;
  }
  .pull-quote {
    margin-top: 0;
  }
}
```

---

### 2. Split-Screen Hero

50/50 image + text hero transitioning to a single-column content flow below. High contrast between the two halves creates immediate visual tension.

**When to use:** Product launches, portfolio hero, brand-forward landing pages, anything where a single image carries the narrative.

**What makes it non-generic:** The hard 50/50 split with contrasting backgrounds (dark text panel / light image panel) creates a compositional tension that centered heroes lack. The image scales subtly on hover, rewarding interaction.

```
+------------------------+-------------------------+
|                        |                         |
|  LEFT PANEL            |  RIGHT PANEL            |
|  (50vw, dark bg)       |  (50vw, light/image)    |
|                        |                         |
|  Brand Name (tracked)  |  Hero Image             |
|  Headline 80px         |  (object-fit: cover)    |
|  Sub 18px              |                         |
|  -- CTA                |  Hover: image scales    |
|                        |  to 105%                |
|                        |                         |
+------------------------+-------------------------+
|                                                   |
|  SINGLE-COLUMN CONTENT BELOW (max-w: 900px)      |
|  Centered, generous vertical padding              |
|                                                   |
+---------------------------------------------------+
```

```html
<section class="split-hero">
  <div class="split-left">
    <span class="brand-marker">Brand Name</span>
    <h1>Hero Headline</h1>
    <p>Supporting subtext</p>
    <a href="#" class="cta">Primary action</a>
  </div>
  <div class="split-right">
    <img src="..." alt="..." />
  </div>
</section>
<main class="content-below">
  <!-- single-column content -->
</main>
```

```css
.split-hero {
  display: grid;
  grid-template-columns: 1fr 1fr;
  height: 100svh;
  overflow: hidden;
}

.split-left {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: clamp(40px, 6vw, 100px);
  background: var(--color-text, #111);
  color: var(--color-bg, #F6F1E7);
}

.brand-marker {
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.3em;
  font-weight: 500;
  margin-bottom: 32px;
  opacity: 0.7;
}

.split-left h1 {
  font-size: clamp(48px, 6vw, 88px);
  line-height: 1.05;
  margin-bottom: 24px;
}

.split-left p {
  font-size: clamp(16px, 1.2vw, 20px);
  line-height: 1.6;
  max-width: 480px;
  opacity: 0.8;
  margin-bottom: 40px;
}

.split-right {
  overflow: hidden;
}

.split-right img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.8s cubic-bezier(0.16, 1, 0.3, 1);
}

.split-hero:hover .split-right img {
  transform: scale(1.05);
}

.content-below {
  max-width: 900px;
  margin: 0 auto;
  padding: clamp(80px, 10vw, 160px) clamp(20px, 5vw, 40px);
}

@media (max-width: 768px) {
  .split-hero {
    grid-template-columns: 1fr;
    height: auto;
  }
  .split-left {
    padding: 60px 24px;
    min-height: 60vh;
  }
  .split-right {
    height: 50vh;
  }
}
```

---

### 3. Full-Bleed Sections

Alternating edge-to-edge color/image sections with contained text. Each section has a distinct background treatment -- color breaks, not gray-on-white banding.

**When to use:** Feature showcases, product walkthroughs, any page that needs strong section boundaries. Works well for conversion-focused pages where each section is a self-contained argument.

**What makes it non-generic:** Backgrounds shift dramatically between sections (dark, accent color, texture) instead of the AI pattern of `bg-white` alternating with `bg-gray-50`. A large decorative counter number adds depth behind content.

```
+-------------------------------------------------+
|  SECTION 1: warm bg (#F6F1E7)                   |
|  centered text, max-width 800px, py: 160px      |
+-------------------------------------------------+
|  SECTION 2: dark bg (#111) -- color break       |
|  2-col: text left (6/12) + video right (6/12)   |
+-------------------------------------------------+
|  SECTION 3: accent bg (terracotta #C96A4A)      |
|  centered headline, large decorative "02"       |
|  behind heading at opacity: 0.08, 400px         |
+-------------------------------------------------+
|  SECTION 4: textured bg (grain overlay)         |
|  3-column staggered cards, images scale hover   |
+-------------------------------------------------+
```

```html
<section class="bleed-section bleed-warm">
  <div class="bleed-content bleed-content--narrow">
    <span class="section-marker">01 -- Overview</span>
    <h2>Section headline</h2>
    <p>Body content...</p>
  </div>
</section>

<section class="bleed-section bleed-dark">
  <div class="bleed-content bleed-content--split">
    <div class="bleed-text">
      <h2>Feature headline</h2>
      <p>Description...</p>
    </div>
    <div class="bleed-visual">
      <video src="..." autoplay muted loop></video>
    </div>
  </div>
</section>

<section class="bleed-section bleed-accent bleed-section--counter" data-counter="02">
  <div class="bleed-content bleed-content--narrow">
    <h2>Accent section headline</h2>
    <p>Supporting text...</p>
  </div>
</section>
```

```css
.bleed-section {
  padding: clamp(80px, 12vw, 160px) clamp(24px, 5vw, 80px);
  position: relative;
  overflow: hidden;
}

.bleed-content {
  max-width: 1200px;
  margin: 0 auto;
}

.bleed-content--narrow {
  max-width: 800px;
  text-align: left;
}

.bleed-content--split {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: clamp(32px, 4vw, 64px);
  align-items: center;
}

/* Background treatments */
.bleed-warm {
  background: var(--color-bg, #F6F1E7);
  color: var(--color-text, #2C2418);
}

.bleed-dark {
  background: #111;
  color: #F6F1E7;
}

.bleed-accent {
  background: var(--color-accent, #C96A4A);
  color: var(--color-bg, #F6F1E7);
}

/* Large decorative counter behind content */
.bleed-section--counter::before {
  content: attr(data-counter);
  position: absolute;
  font-size: clamp(200px, 30vw, 400px);
  font-weight: 900;
  line-height: 1;
  opacity: 0.08;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  user-select: none;
  pointer-events: none;
}

@media (max-width: 768px) {
  .bleed-content--split {
    grid-template-columns: 1fr;
  }
}
```

---

### 4. Asymmetric Grid

Vertical nav rail + asymmetric content splits (2/10, 3/9). The sidebar is a design element, not a navigation utility -- using vertical text or a narrow rail of section markers.

**When to use:** Agency portfolios, architecture firms, fashion, editorial sites, any context where layout IS the design statement.

**What makes it non-generic:** The vertical nav rail with `writing-mode: vertical-rl` is something AI never generates. Asymmetric column splits (not equal thirds) create visual weight and reading direction. A tall image spanning two rows adds compositional depth.

```
+------+--------------------------------------------+
|      |  HEADLINE (9/12 cols, push right)           |
| 3    +------------------------+--------------------|
|      |  Feature card          |  Tall image        |
| COL  |  (5/12)               |  (4/12)            |
|      |                       |  row span 2        |
| NAV  +------------------------+                    |
|      |  Feature card (5/12)  |                    |
| RAIL |                       |                    |
+------+------------------------+--------------------+
```

```html
<div class="asymmetric-layout">
  <nav class="col-nav">
    <span class="nav-label">Portfolio</span>
    <span class="nav-label">About</span>
    <span class="nav-label">Contact</span>
  </nav>

  <h1 class="asymmetric-headline">Main Headline</h1>

  <article class="feature-card feature-1">
    <h3>Feature title</h3>
    <p>Description text...</p>
  </article>

  <article class="feature-card feature-2">
    <h3>Feature title</h3>
    <p>Description text...</p>
  </article>

  <figure class="tall-image">
    <img src="..." alt="..." />
  </figure>
</div>
```

```css
.asymmetric-layout {
  display: grid;
  grid-template-columns: 180px repeat(11, 1fr);
  grid-template-rows: auto auto auto;
  gap: 24px;
  min-height: 100vh;
  padding: 40px;
}

.col-nav {
  grid-column: 1;
  grid-row: 1 / 4;
  writing-mode: vertical-rl;
  text-orientation: mixed;
  display: flex;
  gap: 40px;
  align-items: start;
  padding-top: 40px;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.2em;
}

.asymmetric-headline {
  grid-column: 4 / 13;
  grid-row: 1;
  font-size: clamp(48px, 6vw, 96px);
  line-height: 1.05;
  padding-bottom: 40px;
}

.feature-1 {
  grid-column: 2 / 8;
  grid-row: 2;
}

.feature-2 {
  grid-column: 2 / 8;
  grid-row: 3;
}

.tall-image {
  grid-column: 8 / 12;
  grid-row: 2 / 4;
}
.tall-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

@media (max-width: 900px) {
  .asymmetric-layout {
    grid-template-columns: 1fr;
    grid-template-rows: auto;
  }
  .col-nav {
    writing-mode: horizontal-tb;
    grid-column: 1;
    grid-row: 1;
    flex-direction: row;
  }
  .asymmetric-headline { grid-column: 1; grid-row: 2; }
  .feature-1 { grid-column: 1; grid-row: 3; }
  .feature-2 { grid-column: 1; grid-row: 4; }
  .tall-image { grid-column: 1; grid-row: 5; height: 400px; }
}
```

---

### 5. Single-Column Narrative

Centered max-width text with gutter pull-quotes and full-width image breaks. The classic long-read approach -- typography carries the entire design.

**When to use:** Blog posts, case studies, about pages, founder letters, documentation with personality, any text-first page.

**What makes it non-generic:** Pull-quotes bleed into the left margin with negative margins. Images break out of the text column width. The narrow max-width (720px) forces long-form readability while the bleed elements create rhythm.

```
+-------------------------------------------------+
|              CENTERED NAV (max-w: 800px)        |
+-------------------------------------------------+
|                                                  |
|        HERO IMAGE (full width of column)         |
|        Caption text 13px tracking 0.1em          |
|                                                  |
|        HEADLINE                                  |
|        max-width: 720px, centered                |
|                                                  |
|   < Pull quote bleeds into left margin           |
|        Body text 18px/1.8 max-w 680px            |
|        Body continues...                         |
|                                                  |
|    WIDER IMAGE (breaks out of text column)       |
|                                                  |
|        Body text continues...                    |
+-------------------------------------------------+
```

```html
<article class="narrative">
  <header class="narrative-header">
    <img src="..." alt="..." class="narrative-hero-image" />
    <figcaption class="narrative-caption">Photo credit / caption</figcaption>
    <h1>Article Headline</h1>
    <p class="narrative-dateline">March 2026 -- Author Name</p>
  </header>

  <div class="narrative-body">
    <p>Opening paragraph of body text...</p>

    <blockquote class="narrative-pull-quote">
      "A pull-quote that bleeds into the left margin for visual interest."
    </blockquote>

    <p>Continuation of body text...</p>

    <figure class="narrative-wide-image">
      <img src="..." alt="..." />
    </figure>

    <p>More body text...</p>
  </div>
</article>
```

```css
.narrative {
  max-width: 720px;
  margin: 0 auto;
  padding: 0 clamp(20px, 5vw, 40px);
  font-size: clamp(16px, 1.2vw, 19px);
  line-height: 1.85;
  color: var(--color-text);
}

.narrative-header {
  margin-bottom: 64px;
}

.narrative-hero-image {
  width: 100%;
  margin-bottom: 12px;
}

.narrative-caption {
  font-size: 13px;
  letter-spacing: 0.1em;
  opacity: 0.6;
  margin-bottom: 48px;
}

.narrative h1 {
  font-size: clamp(36px, 5vw, 64px);
  line-height: 1.1;
  margin-bottom: 16px;
}

.narrative-dateline {
  font-size: 14px;
  letter-spacing: 0.05em;
  opacity: 0.5;
  text-transform: uppercase;
}

.narrative-pull-quote {
  margin-left: -120px;
  max-width: 500px;
  font-size: clamp(24px, 2.5vw, 28px);
  line-height: 1.4;
  font-style: italic;
  color: var(--color-accent);
  padding: 32px 0;
  border-left: none;
}

.narrative-wide-image {
  margin: 48px -80px;
  width: calc(100% + 160px);
}
.narrative-wide-image img {
  width: 100%;
}

@media (max-width: 900px) {
  .narrative-pull-quote {
    margin-left: 0;
    max-width: 100%;
  }
  .narrative-wide-image {
    margin: 32px -24px;
    width: calc(100% + 48px);
  }
}
```

---

### 6. Sticky Scroll Storytelling

Pinned image/visual with scrolling text panels. The visual stays fixed while text panels scroll past, each triggering a state change in the visual. Narrative-driven, immersive.

**When to use:** Product feature walkthroughs, case study timelines, any story told in stages, data visualizations that change with context.

**What makes it non-generic:** Scroll-linked state changes are something AI almost never produces. The pinned visual creates a cinematic experience. The text panels function as narrative beats, not card grids.

```
+-------------------------------------------------+
|  [STICKY VISUAL -- pins to viewport]            |
|  +-------------------------------------------+  |
|  |  Background image / 3D scene / video      |  |
|  |  Changes state as user scrolls            |  |
|  +-------------------------------------------+  |
|                                                  |
|  [SCROLLABLE TEXT COLUMN -- overlaid right]      |
|  Panel 1 text (visible at scroll 0-25%)         |
|  Panel 2 text (visible at scroll 25-50%)        |
|  Panel 3 text (visible at scroll 50-75%)        |
|  Panel 4 text (visible at scroll 75-100%)       |
+-------------------------------------------------+
```

```html
<section class="sticky-story">
  <div class="sticky-visual">
    <img src="..." alt="..." class="sticky-image" />
    <!-- or video, canvas, 3D element -->
  </div>
  <div class="text-panels">
    <div class="text-panel" data-step="1">
      <h3>Step one headline</h3>
      <p>Description for the first stage...</p>
    </div>
    <div class="text-panel" data-step="2">
      <h3>Step two headline</h3>
      <p>Description for the second stage...</p>
    </div>
    <div class="text-panel" data-step="3">
      <h3>Step three headline</h3>
      <p>Description for the third stage...</p>
    </div>
    <div class="text-panel" data-step="4">
      <h3>Step four headline</h3>
      <p>Description for the final stage...</p>
    </div>
  </div>
</section>
```

```css
.sticky-story {
  position: relative;
  height: 400vh; /* 4 panels x 100vh each */
}

.sticky-visual {
  position: sticky;
  top: 0;
  height: 100vh;
  width: 100%;
  overflow: hidden;
  z-index: 1;
}

.sticky-visual img,
.sticky-visual video {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.text-panels {
  position: absolute;
  top: 0;
  right: 8%;
  width: 40%;
  padding-top: 20vh;
  z-index: 2;
}

.text-panel {
  height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.5s ease;
}

.text-panel.active {
  opacity: 1;
}

.text-panel h3 {
  font-size: clamp(28px, 3vw, 40px);
  margin-bottom: 16px;
}

.text-panel p {
  font-size: clamp(16px, 1.2vw, 19px);
  line-height: 1.7;
  max-width: 480px;
}

/* Background for text readability over images */
.text-panel::before {
  content: '';
  position: absolute;
  inset: 15% -20% 15% -10%;
  background: var(--color-bg, rgba(255,255,255,0.9));
  border-radius: 8px;
  z-index: -1;
  backdrop-filter: blur(8px);
}

@media (max-width: 768px) {
  .text-panels {
    width: 85%;
    right: 7.5%;
    left: 7.5%;
  }
}
```

```javascript
/* Minimal JS to activate panels on scroll */
const story = document.querySelector('.sticky-story');
const panels = document.querySelectorAll('.text-panel');

function updatePanels() {
  const rect = story.getBoundingClientRect();
  const progress = -rect.top / (rect.height - window.innerHeight);
  const stepSize = 1 / panels.length;

  panels.forEach((panel, i) => {
    const start = i * stepSize;
    const end = (i + 1) * stepSize;
    panel.classList.toggle('active', progress >= start && progress < end);
  });
}

window.addEventListener('scroll', updatePanels, { passive: true });
updatePanels();
```

---

## Dashboard Layouts

---

### 1. Sidebar + Main

240px sidebar, fluid main content, optional 320px inspector/context panel. The workhorse layout for data-rich applications.

**When to use:** Admin panels, analytics dashboards, project management tools, CRM interfaces.

**What makes it non-generic:** The optional right inspector panel (togglable) elevates this beyond the standard sidebar-plus-cards. Grid areas make restructuring trivial. The sidebar collapses to an off-canvas drawer on mobile instead of disappearing.

```
+--------+--------------------------------------+
|        |  -- Header / Top bar                 |
| SIDE   |  Search -----------------  Av  Bell  |
| BAR    +----------------------+---------------+
|        |  MAIN PANEL          |  RIGHT PANEL  |
| 240px  |  Metric cards row    |  (inspector)  |
|        |  +--+ +--+ +--+     |  320px        |
| Nav    |  +--+ +--+ +--+     |               |
| items  |  Data table / chart  |  Detail feed  |
|        |                      |               |
+--------+----------------------+---------------+
```

```html
<div class="dashboard-shell">
  <aside class="sidebar">
    <div class="sidebar-logo">Logo</div>
    <nav class="sidebar-nav">
      <a href="#" class="nav-item active">Dashboard</a>
      <a href="#" class="nav-item">Projects</a>
      <a href="#" class="nav-item">Reports</a>
      <a href="#" class="nav-item">Settings</a>
    </nav>
  </aside>
  <header class="dashboard-header">
    <input type="search" placeholder="Search..." class="header-search" />
    <div class="header-actions"><!-- avatar, notifications --></div>
  </header>
  <main class="dashboard-main">
    <!-- metric cards, tables, charts -->
  </main>
  <aside class="dashboard-aside">
    <!-- context panel / inspector -->
  </aside>
</div>
```

```css
.dashboard-shell {
  display: grid;
  grid-template-columns: 240px 1fr 320px;
  grid-template-rows: 64px 1fr;
  grid-template-areas:
    "sidebar header  header"
    "sidebar main    aside";
  height: 100vh;
  overflow: hidden;
  background: var(--color-bg);
}

.sidebar {
  grid-area: sidebar;
  overflow-y: auto;
  background: var(--color-surface);
  border-right: 1px solid var(--color-border);
  padding: 20px 0;
}

.sidebar-logo {
  padding: 0 24px 32px;
  font-weight: 700;
  font-size: 18px;
}

.nav-item {
  display: block;
  padding: 10px 24px;
  font-size: 14px;
  color: var(--color-text-muted);
  text-decoration: none;
  transition: color 0.15s, background 0.15s;
}
.nav-item:hover {
  color: var(--color-text);
  background: var(--color-bg);
}
.nav-item.active {
  color: var(--color-accent);
  background: var(--color-bg);
  font-weight: 600;
}

.dashboard-header {
  grid-area: header;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  border-bottom: 1px solid var(--color-border);
}

.header-search {
  width: 320px;
  padding: 8px 16px;
  border: 1px solid var(--color-border);
  border-radius: 6px;
  background: var(--color-surface);
  font-size: 14px;
}

.dashboard-main {
  grid-area: main;
  overflow-y: auto;
  padding: 32px;
}

.dashboard-aside {
  grid-area: aside;
  overflow-y: auto;
  border-left: 1px solid var(--color-border);
  padding: 24px;
}

/* Collapse to single column on mobile */
@media (max-width: 1024px) {
  .dashboard-shell {
    grid-template-columns: 1fr;
    grid-template-rows: 64px 1fr;
    grid-template-areas:
      "header"
      "main";
  }
  .sidebar {
    position: fixed;
    left: 0; top: 0; bottom: 0;
    width: 240px;
    transform: translateX(-100%);
    z-index: 50;
    transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  }
  .sidebar.open {
    transform: translateX(0);
  }
  .dashboard-aside {
    display: none;
  }
}
```

---

### 2. Top-Nav + Panels

Horizontal navigation with a page title bar, then a 3fr/2fr content split below. Tab-style navigation works well for tools with fewer top-level sections.

**When to use:** Analytics tools, reporting dashboards, settings-heavy apps, tools where the primary navigation is shallow (5-8 items).

**What makes it non-generic:** The 3fr/2fr split (not 1:1 or 2:1) creates an intentional primary/secondary relationship. The secondary panel subdivides vertically for metrics + detail, avoiding the flat card-grid pattern.

```
+-------------------------------------------------+
|  LOGO  TAB  TAB  TAB  TAB         Profile  Help |
+-------------------------------------------------+
|  Page title + breadcrumb                        |
|  Action buttons                                 |
+----------------------------+--------------------+
|  Primary panel             |  Metric 1  Metric 2|
|  (main content,            +--------------------+
|  ~60% width)               |  Secondary panel   |
|                            |  (charts, ~40%)    |
+----------------------------+--------------------+
```

```html
<div class="topnav-dashboard">
  <nav class="topnav">
    <span class="topnav-logo">Logo</span>
    <div class="topnav-tabs">
      <a href="#" class="tab active">Overview</a>
      <a href="#" class="tab">Analytics</a>
      <a href="#" class="tab">Reports</a>
      <a href="#" class="tab">Settings</a>
    </div>
    <div class="topnav-actions"><!-- profile, help --></div>
  </nav>
  <div class="page-header">
    <div>
      <p class="breadcrumb">Dashboard / Analytics</p>
      <h1 class="page-title">Analytics Overview</h1>
    </div>
    <div class="page-actions">
      <button>Export</button>
      <button class="btn-primary">New Report</button>
    </div>
  </div>
  <div class="panel-grid">
    <main class="panel-primary">
      <!-- primary content: table, chart, list -->
    </main>
    <aside class="panel-secondary">
      <div class="metric-row">
        <div class="metric-card"><!-- metric 1 --></div>
        <div class="metric-card"><!-- metric 2 --></div>
      </div>
      <div class="secondary-content">
        <!-- charts, activity feed -->
      </div>
    </aside>
  </div>
</div>
```

```css
.topnav-dashboard {
  display: grid;
  grid-template-rows: 56px 80px 1fr;
  height: 100vh;
  overflow: hidden;
}

.topnav {
  display: flex;
  align-items: center;
  padding: 0 32px;
  gap: 32px;
  border-bottom: 1px solid var(--color-border);
}

.topnav-logo {
  font-weight: 700;
  font-size: 18px;
  margin-right: 16px;
}

.topnav-tabs {
  display: flex;
  gap: 4px;
}

.tab {
  padding: 8px 16px;
  font-size: 14px;
  text-decoration: none;
  color: var(--color-text-muted);
  border-radius: 6px;
  transition: color 0.15s, background 0.15s;
}
.tab:hover { color: var(--color-text); background: var(--color-surface); }
.tab.active { color: var(--color-text); font-weight: 600; background: var(--color-surface); }

.topnav-actions {
  margin-left: auto;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  border-bottom: 1px solid var(--color-border);
}

.breadcrumb {
  font-size: 12px;
  color: var(--color-text-muted);
  margin-bottom: 4px;
}
.page-title {
  font-size: 20px;
  font-weight: 600;
}

.panel-grid {
  display: grid;
  grid-template-columns: 3fr 2fr;
  gap: 24px;
  padding: 24px;
  overflow: hidden;
}

.panel-primary {
  overflow-y: auto;
}

.panel-secondary {
  display: grid;
  grid-template-rows: auto 1fr;
  gap: 24px;
  overflow-y: auto;
}

.metric-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

@media (max-width: 900px) {
  .panel-grid {
    grid-template-columns: 1fr;
  }
}
```

---

### 3. Command-Palette-First

Minimal chrome with cmd+k modal as primary navigation. The workspace below changes per task context. Inspired by Linear, Raycast, and Arc -- navigation is search-driven, not menu-driven.

**When to use:** Power-user tools, developer products, workflow apps, anything where speed > discoverability. Pair with keyboard shortcuts.

**What makes it non-generic:** AI never generates command-palette-first interfaces. The minimal top bar + contextual workspace pattern requires understanding of user intent hierarchies that grid-based dashboards ignore. The palette itself is the primary UI element.

```
+-------------------------------------------------+
|  --  LOGO                   Cmd+K Search  Avatar |
+-------------------------------------------------+
|                                                  |
|  [Contextual workspace -- changes per task]      |
|                                                  |
|  +-----------------------------------------+    |
|  |  CMD+K COMMAND PALETTE (modal overlay)  |    |
|  |  -----------------------------------    |    |
|  |  > search everything...                 |    |
|  |  Recent: Dashboard, Reports, Settings   |    |
|  |  Commands: New, Export, Share...         |    |
|  +-----------------------------------------+    |
|                                                  |
+-------------------------------------------------+
```

```html
<div class="cmd-app">
  <header class="cmd-header">
    <span class="cmd-logo">Logo</span>
    <button class="cmd-trigger" aria-label="Open command palette">
      <kbd>Cmd</kbd> + <kbd>K</kbd>
    </button>
    <div class="cmd-avatar"><!-- user avatar --></div>
  </header>
  <main class="cmd-workspace">
    <!-- contextual content renders here -->
  </main>
</div>

<!-- Command Palette (toggled via JS) -->
<div class="cmd-palette-overlay" role="dialog" aria-modal="true" hidden>
  <div class="cmd-palette-modal">
    <input
      type="text"
      class="cmd-input"
      placeholder="Type a command or search..."
      autofocus
    />
    <div class="cmd-results">
      <div class="cmd-group">
        <span class="cmd-group-label">Recent</span>
        <a href="#" class="cmd-item">Dashboard</a>
        <a href="#" class="cmd-item">Analytics Report</a>
        <a href="#" class="cmd-item">Team Settings</a>
      </div>
      <div class="cmd-group">
        <span class="cmd-group-label">Commands</span>
        <a href="#" class="cmd-item">New Project</a>
        <a href="#" class="cmd-item">Export Data</a>
        <a href="#" class="cmd-item">Invite Member</a>
      </div>
    </div>
  </div>
</div>
```

```css
.cmd-app {
  display: grid;
  grid-template-rows: 52px 1fr;
  height: 100vh;
  background: var(--color-bg);
}

.cmd-header {
  display: flex;
  align-items: center;
  padding: 0 24px;
  gap: 16px;
  border-bottom: 1px solid var(--color-border);
}

.cmd-logo {
  font-weight: 700;
  font-size: 16px;
}

.cmd-trigger {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 6px 12px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  background: var(--color-surface);
  color: var(--color-text-muted);
  font-size: 13px;
  cursor: pointer;
  transition: border-color 0.15s;
}
.cmd-trigger:hover {
  border-color: var(--color-text-muted);
}
.cmd-trigger kbd {
  background: var(--color-bg);
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 11px;
  font-family: inherit;
}

.cmd-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--color-surface);
}

.cmd-workspace {
  overflow-y: auto;
  padding: 32px;
}

/* Command Palette Overlay */
.cmd-palette-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding-top: 15vh;
  z-index: 1000;
  backdrop-filter: blur(4px);
}

.cmd-palette-modal {
  width: min(640px, 90vw);
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 12px;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.25);
  overflow: hidden;
}

.cmd-input {
  width: 100%;
  padding: 20px 24px;
  font-size: 18px;
  border: none;
  background: transparent;
  outline: none;
  color: var(--color-text);
  border-bottom: 1px solid var(--color-border);
}

.cmd-results {
  max-height: 400px;
  overflow-y: auto;
  padding: 8px;
}

.cmd-group {
  padding: 8px 0;
}
.cmd-group + .cmd-group {
  border-top: 1px solid var(--color-border);
}

.cmd-group-label {
  display: block;
  padding: 4px 16px;
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--color-text-muted);
}

.cmd-item {
  display: block;
  padding: 10px 16px;
  font-size: 14px;
  text-decoration: none;
  color: var(--color-text);
  border-radius: 6px;
  transition: background 0.1s;
}
.cmd-item:hover,
.cmd-item[aria-selected="true"] {
  background: var(--color-bg);
}
```

```javascript
/* Minimal command palette toggle */
const overlay = document.querySelector('.cmd-palette-overlay');
const input = document.querySelector('.cmd-input');

function openPalette() {
  overlay.hidden = false;
  input.focus();
}
function closePalette() {
  overlay.hidden = true;
  input.value = '';
}

document.addEventListener('keydown', (e) => {
  if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
    e.preventDefault();
    overlay.hidden ? openPalette() : closePalette();
  }
  if (e.key === 'Escape') closePalette();
});

overlay.addEventListener('click', (e) => {
  if (e.target === overlay) closePalette();
});

document.querySelector('.cmd-trigger').addEventListener('click', openPalette);
```
