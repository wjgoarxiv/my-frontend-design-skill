#!/usr/bin/env python3
"""
init_frontend.py - Project scaffolding tool for frontend design projects.

Generates a starter project with tone-matched typography, color palettes,
and layout structure. Ensures new projects start with distinctive design
choices rather than AI defaults.

Python 3.8+ stdlib only. No external dependencies.
"""

import argparse
import os
import sys
import textwrap
from pathlib import Path
from typing import Dict, List, Tuple

# ---------------------------------------------------------------------------
# Tone definitions
# ---------------------------------------------------------------------------

VALID_TONES = [
    "brutally-minimal",
    "maximalist-chaos",
    "retro-futuristic",
    "organic-natural",
    "luxury-editorial",
    "brutalist-raw",
    "art-deco-geometric",
    "soft-pastel",
    "industrial-utilitarian",
    "neo-memphis",
    "swiss-modernist",
    "japanese-minimal",
    "retrofuture-terminal",
    "nordic-calm",
    "tokyo-neon",
    "desert-warmth",
]

# Font pairings: (display_font, body_font, google_fonts_import_url)
TONE_FONTS: Dict[str, Tuple[str, str, str]] = {
    "brutally-minimal": (
        "Instrument Serif",
        "DM Sans",
        "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Instrument+Serif&display=swap",
    ),
    "maximalist-chaos": (
        "Anybody",
        "Syne",
        "https://fonts.googleapis.com/css2?family=Anybody:wght@400;700;900&family=Syne:wght@400;600;800&display=swap",
    ),
    "retro-futuristic": (
        "Orbitron",
        "IBM Plex Mono",
        "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Orbitron:wght@400;700;900&display=swap",
    ),
    "organic-natural": (
        "Fraunces",
        "Outfit",
        "https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,700&family=Outfit:wght@300;400;600&display=swap",
    ),
    "luxury-editorial": (
        "Playfair Display",
        "Source Serif 4",
        "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Source+Serif+4:wght@300;400;600&display=swap",
    ),
    "brutalist-raw": (
        "Space Mono",
        "Azeret Mono",
        "https://fonts.googleapis.com/css2?family=Azeret+Mono:wght@400;600&family=Space+Mono:wght@400;700&display=swap",
    ),
    "art-deco-geometric": (
        "Poiret One",
        "Josefin Sans",
        "https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@300;400;600&family=Poiret+One&display=swap",
    ),
    "soft-pastel": (
        "Gilda Display",
        "Nunito",
        "https://fonts.googleapis.com/css2?family=Gilda+Display&family=Nunito:wght@300;400;600&display=swap",
    ),
    "industrial-utilitarian": (
        "Anton",
        "Barlow",
        "https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;500;700&display=swap",
    ),
    "neo-memphis": (
        "Rubik",
        "Work Sans",
        "https://fonts.googleapis.com/css2?family=Rubik:wght@400;700;900&family=Work+Sans:wght@400;500;700&display=swap",
    ),
    "swiss-modernist": (
        "Helvetica Neue, Neue Haas Grotesk, Haas Grotesk",
        "Crimson Pro",
        "https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@400;600&display=swap",
    ),
    "japanese-minimal": (
        "Cormorant Garamond",
        "Zen Kaku Gothic New",
        "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=Zen+Kaku+Gothic+New:wght@300;400;500&display=swap",
    ),
    "retrofuture-terminal": (
        "VT323",
        "Fira Code",
        "https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=VT323&display=swap",
    ),
    "nordic-calm": (
        "Lora",
        "Karla",
        "https://fonts.googleapis.com/css2?family=Karla:wght@300;400;600&family=Lora:wght@400;600;700&display=swap",
    ),
    "tokyo-neon": (
        "Bowlby One SC",
        "Exo 2",
        "https://fonts.googleapis.com/css2?family=Bowlby+One+SC&family=Exo+2:wght@300;400;700&display=swap",
    ),
    "desert-warmth": (
        "Libre Baskerville",
        "Figtree",
        "https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;600&family=Libre+Baskerville:wght@400;700&display=swap",
    ),
}

# Color palettes: (surface, text, accent, muted, highlight, border)
TONE_COLORS: Dict[str, Dict[str, str]] = {
    "brutally-minimal": {
        "surface": "#fafaf9", "text": "#1c1917", "accent": "#dc2626",
        "muted": "#a8a29e", "highlight": "#fef2f2", "border": "#e7e5e4",
    },
    "maximalist-chaos": {
        "surface": "#fffbeb", "text": "#1e1b4b", "accent": "#f43f5e",
        "muted": "#c084fc", "highlight": "#fef08a", "border": "#818cf8",
    },
    "retro-futuristic": {
        "surface": "#0f172a", "text": "#e2e8f0", "accent": "#22d3ee",
        "muted": "#64748b", "highlight": "#0e7490", "border": "#334155",
    },
    "organic-natural": {
        "surface": "#fefce8", "text": "#365314", "accent": "#84cc16",
        "muted": "#a3e635", "highlight": "#ecfccb", "border": "#d9f99d",
    },
    "luxury-editorial": {
        "surface": "#fffbf0", "text": "#292524", "accent": "#b45309",
        "muted": "#a8a29e", "highlight": "#fef3c7", "border": "#d6d3d1",
    },
    "brutalist-raw": {
        "surface": "#ffffff", "text": "#000000", "accent": "#ef4444",
        "muted": "#737373", "highlight": "#fef08a", "border": "#000000",
    },
    "art-deco-geometric": {
        "surface": "#1a1a2e", "text": "#eee8d5", "accent": "#d4a574",
        "muted": "#6b6b8d", "highlight": "#2d2d5e", "border": "#d4a574",
    },
    "soft-pastel": {
        "surface": "#fdf2f8", "text": "#4a4458", "accent": "#c084fc",
        "muted": "#d8b4fe", "highlight": "#fce7f3", "border": "#e9d5ff",
    },
    "industrial-utilitarian": {
        "surface": "#f5f5f4", "text": "#1c1917", "accent": "#ea580c",
        "muted": "#78716c", "highlight": "#fff7ed", "border": "#a8a29e",
    },
    "neo-memphis": {
        "surface": "#fef9c3", "text": "#1e1b4b", "accent": "#e11d48",
        "muted": "#6366f1", "highlight": "#bfdbfe", "border": "#000000",
    },
    "swiss-modernist": {
        "surface": "#ffffff", "text": "#18181b", "accent": "#dc2626",
        "muted": "#a1a1aa", "highlight": "#f4f4f5", "border": "#e4e4e7",
    },
    "japanese-minimal": {
        "surface": "#faf9f6", "text": "#3f3f46", "accent": "#9f1239",
        "muted": "#a1a1aa", "highlight": "#fff1f2", "border": "#e4e4e7",
    },
    "retrofuture-terminal": {
        "surface": "#0a0a0a", "text": "#22c55e", "accent": "#22c55e",
        "muted": "#4ade80", "highlight": "#052e16", "border": "#166534",
    },
    "nordic-calm": {
        "surface": "#f8fafc", "text": "#334155", "accent": "#0d9488",
        "muted": "#94a3b8", "highlight": "#f0fdfa", "border": "#cbd5e1",
    },
    "tokyo-neon": {
        "surface": "#0f0f1a", "text": "#f0abfc", "accent": "#f0abfc",
        "muted": "#6b21a8", "highlight": "#1e1b4b", "border": "#581c87",
    },
    "desert-warmth": {
        "surface": "#fffbf5", "text": "#44403c", "accent": "#c2410c",
        "muted": "#a8a29e", "highlight": "#fff7ed", "border": "#e7e5e4",
    },
}

VALID_FRAMEWORKS = ["html", "react", "vue", "svelte"]
VALID_TYPES = ["landing-page", "dashboard", "component", "poster", "web-app"]


# ---------------------------------------------------------------------------
# Template generators
# ---------------------------------------------------------------------------


def generate_design_tokens_css(tone: str) -> str:
    """Generate design-tokens.css with tone-matched values."""
    colors = TONE_COLORS[tone]
    display_font, body_font, _ = TONE_FONTS[tone]

    return textwrap.dedent(f"""\
    /*
     * Design Tokens — {tone}
     * Auto-generated by init_frontend.py
     *
     * Edit these values to match your brand. The variable names
     * are semantic so they work across light/dark modes.
     */

    :root {{
      /* ── Typography ────────────────────────────────────── */
      --font-display: '{display_font}', serif;
      --font-body: '{body_font}', sans-serif;

      --text-xs:   clamp(0.70rem, 0.65rem + 0.25vw, 0.75rem);
      --text-sm:   clamp(0.80rem, 0.75rem + 0.25vw, 0.875rem);
      --text-base: clamp(0.95rem, 0.90rem + 0.25vw, 1.0625rem);
      --text-lg:   clamp(1.125rem, 1.0rem + 0.5vw, 1.25rem);
      --text-xl:   clamp(1.25rem, 1.1rem + 0.75vw, 1.5rem);
      --text-2xl:  clamp(1.5rem, 1.2rem + 1.5vw, 2.0rem);
      --text-3xl:  clamp(2.0rem, 1.5rem + 2.5vw, 3.0rem);
      --text-4xl:  clamp(2.5rem, 1.8rem + 3.5vw, 4.5rem);
      --text-hero: clamp(3.0rem, 2.0rem + 5vw, 7.0rem);

      --leading-tight:  1.15;
      --leading-snug:   1.3;
      --leading-normal: 1.6;
      --leading-loose:  1.8;

      --tracking-tight:  -0.02em;
      --tracking-normal:  0;
      --tracking-wide:    0.025em;
      --tracking-wider:   0.05em;

      /* ── Colors ────────────────────────────────────────── */
      --color-surface:   {colors['surface']};
      --color-text:      {colors['text']};
      --color-accent:    {colors['accent']};
      --color-muted:     {colors['muted']};
      --color-highlight: {colors['highlight']};
      --color-border:    {colors['border']};

      /* ── Spacing (based on 4px grid) ───────────────────── */
      --space-1:  0.25rem;   /*  4px */
      --space-2:  0.5rem;    /*  8px */
      --space-3:  0.75rem;   /* 12px */
      --space-4:  1rem;      /* 16px */
      --space-6:  1.5rem;    /* 24px */
      --space-8:  2rem;      /* 32px */
      --space-12: 3rem;      /* 48px */
      --space-16: 4rem;      /* 64px */
      --space-24: 6rem;      /* 96px */
      --space-32: 8rem;      /* 128px */

      /* ── Border Radius ─────────────────────────────────── */
      --radius-sm:   2px;
      --radius-md:   4px;
      --radius-lg:   8px;
      --radius-xl:   12px;
      --radius-full: 9999px;

      /* ── Shadows (subtle, NOT Tailwind defaults) ───────── */
      --shadow-xs:  0 1px 2px rgba(0, 0, 0, 0.04);
      --shadow-sm:  0 2px 4px rgba(0, 0, 0, 0.06);
      --shadow-md:  0 4px 12px rgba(0, 0, 0, 0.08);
      --shadow-lg:  0 8px 24px rgba(0, 0, 0, 0.10);
      --shadow-xl:  0 16px 48px rgba(0, 0, 0, 0.12);

      /* ── Transitions ───────────────────────────────────── */
      --ease-out-expo:  cubic-bezier(0.16, 1, 0.3, 1);
      --ease-out-quart: cubic-bezier(0.25, 1, 0.5, 1);
      --ease-in-out:    cubic-bezier(0.45, 0, 0.55, 1);
      --ease-spring:    cubic-bezier(0.34, 1.56, 0.64, 1);

      --duration-fast:   120ms;
      --duration-normal: 200ms;
      --duration-slow:   400ms;
      --duration-slower: 700ms;

      /* ── Breakpoints (reference only; use in @media) ──── */
      /* --bp-sm:  640px;  */
      /* --bp-md:  768px;  */
      /* --bp-lg:  1024px; */
      /* --bp-xl:  1280px; */
    }}

    /* ── Dark mode overrides ─────────────────────────────── */
    @media (prefers-color-scheme: dark) {{
      :root {{
        --color-surface:   #1a1a1a;
        --color-text:      #e5e5e5;
        --color-accent:    {colors['accent']};
        --color-muted:     #525252;
        --color-highlight: #262626;
        --color-border:    #404040;

        --shadow-xs:  0 1px 2px rgba(0, 0, 0, 0.20);
        --shadow-sm:  0 2px 4px rgba(0, 0, 0, 0.25);
        --shadow-md:  0 4px 12px rgba(0, 0, 0, 0.30);
        --shadow-lg:  0 8px 24px rgba(0, 0, 0, 0.35);
        --shadow-xl:  0 16px 48px rgba(0, 0, 0, 0.40);
      }}
    }}
    """)


def generate_design_brief(project_name: str, tone: str, framework: str) -> str:
    """Generate design-brief.md from the template with tone pre-filled."""
    tone_display = tone.replace("-", " ").title()
    return textwrap.dedent(f"""\
    # Design Brief: {project_name}

    ## Purpose
    {{What does this page/app need to accomplish? Who is it for?}}

    ## Audience
    {{Primary audience: demographics, technical level, what they care about}}

    ## Tone
    {{Pick ONE from: brutally minimal | maximalist chaos | retro-futuristic | organic/natural | luxury editorial | brutalist/raw | art deco/geometric | soft/pastel | industrial/utilitarian | neo-Memphis | Swiss modernist | Japanese minimal | retrofuture terminal | Nordic calm | Tokyo neon | desert warmth}}

    **Chosen tone:** {tone_display}

    ## Visual References
    {{2-3 URLs of sites or images with the right vibe}}
    -
    -
    -

    ## Constraints
    - **Framework:** {framework}
    - **Browser support:** {{modern only | IE11+ | mobile-first}}
    - **Performance budget:** {{if any}}
    - **Existing brand:** {{colors, logos, guidelines -- or "none, create from scratch"}}

    ## Differentiation
    {{What is the ONE thing a visitor will remember about this design?}}

    ## Content
    - **Headline:**
    - **Supporting copy:**
    - **CTA text:**
    - **Imagery notes:** {{photography style, illustration, abstract, etc.}}

    ## Anti-Slop Checklist (pre-flight)
    - [ ] Tone is named (not "clean modern")
    - [ ] Display font is NOT Inter/Roboto/Arial
    - [ ] Color palette is NOT purple-on-white
    - [ ] Layout is NOT symmetric 3-column cards
    - [ ] At least one grid-breaking element planned
    - [ ] Copy headlines carry specific meaning
    """)


def get_layout_for_type(project_type: str) -> str:
    """Return HTML body content matching the project type."""
    layouts = {
        "landing-page": textwrap.dedent("""\
          <!-- Hero: full-bleed, single focal point -->
          <section class="hero">
            <h1 class="hero__headline">Your Headline Here</h1>
            <p class="hero__subtext">One sentence that says everything.</p>
            <a href="#" class="hero__cta">Call to Action</a>
          </section>

          <!-- Feature: asymmetric layout, NOT 3-column cards -->
          <section class="feature">
            <div class="feature__content">
              <h2>Feature Section</h2>
              <p>Use asymmetric layouts. Vary column widths. Break the grid.</p>
            </div>
            <div class="feature__visual">
              <!-- Image, illustration, or decorative element -->
            </div>
          </section>

          <!-- Social proof: minimal, authentic -->
          <section class="proof">
            <blockquote class="proof__quote">
              "A real quote from a real person."
              <cite>-- Name, Role</cite>
            </blockquote>
          </section>

          <!-- CTA: clear, single action -->
          <section class="cta-section">
            <h2>Final Call to Action</h2>
            <a href="#" class="cta-section__button">Get Started</a>
          </section>"""),
        "dashboard": textwrap.dedent("""\
          <!-- Dashboard: sidebar + main content area -->
          <div class="dashboard">
            <aside class="dashboard__sidebar">
              <nav class="sidebar__nav">
                <a href="#" class="sidebar__link sidebar__link--active">Overview</a>
                <a href="#" class="sidebar__link">Tasks</a>
                <a href="#" class="sidebar__link">Reports</a>
                <a href="#" class="sidebar__link">Settings</a>
              </nav>
            </aside>
            <main class="dashboard__main">
              <header class="dashboard__header">
                <h1>Dashboard</h1>
              </header>
              <div class="dashboard__content">
                <!-- Dense, functional content here -->
                <div class="dashboard__panel">
                  <h2>Panel Title</h2>
                  <p>Content goes here. Keep it dense and functional.</p>
                </div>
              </div>
            </main>
          </div>"""),
        "component": textwrap.dedent("""\
          <!-- Component showcase -->
          <main class="showcase">
            <header class="showcase__header">
              <h1>Component Library</h1>
              <p>Design tokens and reusable components.</p>
            </header>
            <section class="showcase__section">
              <h2>Buttons</h2>
              <div class="showcase__row">
                <button class="btn btn--primary">Primary</button>
                <button class="btn btn--secondary">Secondary</button>
                <button class="btn btn--ghost">Ghost</button>
              </div>
            </section>
            <section class="showcase__section">
              <h2>Typography</h2>
              <h1>Heading 1</h1>
              <h2>Heading 2</h2>
              <h3>Heading 3</h3>
              <p>Body text in the chosen body font.</p>
              <p class="text--muted">Muted supporting text.</p>
            </section>
          </main>"""),
        "poster": textwrap.dedent("""\
          <!-- Poster: single dramatic composition -->
          <main class="poster">
            <div class="poster__background">
              <!-- Atmospheric background: gradient mesh, noise, or image -->
            </div>
            <div class="poster__content">
              <h1 class="poster__title">EVENT NAME</h1>
              <div class="poster__details">
                <span class="poster__date">Date</span>
                <span class="poster__venue">Venue</span>
              </div>
              <p class="poster__description">One powerful line.</p>
              <a href="#" class="poster__action">Get Tickets</a>
            </div>
          </main>"""),
        "web-app": textwrap.dedent("""\
          <!-- Web app: header + main with functional layout -->
          <div class="app">
            <header class="app__header">
              <div class="app__logo">App Name</div>
              <nav class="app__nav">
                <a href="#" class="app__nav-link">Home</a>
                <a href="#" class="app__nav-link">Features</a>
                <a href="#" class="app__nav-link">Account</a>
              </nav>
            </header>
            <main class="app__main">
              <div class="app__content">
                <!-- Primary content area -->
                <h1>Welcome</h1>
                <p>Application content goes here.</p>
              </div>
              <aside class="app__aside">
                <!-- Secondary info, filters, or context -->
              </aside>
            </main>
          </div>"""),
    }
    return layouts.get(project_type, layouts["landing-page"])


def generate_html_starter(
    project_name: str, tone: str, project_type: str
) -> str:
    """Generate a starter index.html with tone-matched design."""
    display_font, body_font, font_url = TONE_FONTS[tone]
    colors = TONE_COLORS[tone]
    layout = get_layout_for_type(project_type)

    return textwrap.dedent(f"""\
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>{project_name}</title>

      <!--
        Design decisions ({tone}):
        - Display font: {display_font} (distinctive, not a default AI choice)
        - Body font: {body_font} (readable, pairs well with display)
        - Color palette: custom, not Tailwind defaults
        - Layout: {project_type} pattern with intentional asymmetry
      -->

      <!-- Google Fonts: tone-matched pairing -->
      <link rel="preconnect" href="https://fonts.googleapis.com">
      <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
      <link href="{font_url}" rel="stylesheet">

      <!-- Design tokens -->
      <link rel="stylesheet" href="src/design-tokens.css">

      <style>
        /* ── Reset ─────────────────────────────────────── */
        *, *::before, *::after {{
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }}

        /* ── Base ──────────────────────────────────────── */
        html {{
          font-size: 100%;
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }}

        body {{
          font-family: var(--font-body);
          font-size: var(--text-base);
          line-height: var(--leading-normal);
          color: var(--color-text);
          background-color: var(--color-surface);
        }}

        /* ── Typography ───────────────────────────────── */
        h1, h2, h3 {{
          font-family: var(--font-display);
          line-height: var(--leading-tight);
          letter-spacing: var(--tracking-tight);
        }}

        h1 {{ font-size: var(--text-hero); }}
        h2 {{ font-size: var(--text-3xl); }}
        h3 {{ font-size: var(--text-2xl); }}

        a {{
          color: var(--color-accent);
          text-decoration: none;
          transition: opacity var(--duration-normal) var(--ease-out-quart);
        }}
        a:hover {{ opacity: 0.8; }}

        /* ── Layout ────────────────────────────────────── */
        .hero {{
          min-height: 80vh;
          display: flex;
          flex-direction: column;
          justify-content: center;
          padding: var(--space-8) var(--space-6);
          max-width: 72rem;
          margin: 0 auto;
        }}

        .hero__headline {{
          max-width: 18ch;
        }}

        .hero__subtext {{
          font-size: var(--text-lg);
          color: var(--color-muted);
          margin-top: var(--space-4);
          max-width: 45ch;
        }}

        .hero__cta {{
          display: inline-block;
          margin-top: var(--space-8);
          padding: var(--space-3) var(--space-6);
          background: var(--color-accent);
          color: var(--color-surface);
          border-radius: var(--radius-md);
          font-weight: 600;
          transition: transform var(--duration-normal) var(--ease-spring);
        }}
        .hero__cta:hover {{
          transform: translateY(-2px);
          opacity: 1;
        }}

        /* ── Responsive ───────────────────────────────── */
        @media (max-width: 768px) {{
          .hero {{
            min-height: 60vh;
            padding: var(--space-6) var(--space-4);
          }}
        }}
      </style>
    </head>
    <body>
    {textwrap.indent(layout, '  ')}
    </body>
    </html>
    """)


def generate_react_starter(project_name: str, tone: str, project_type: str) -> str:
    """Generate a starter App.tsx for React projects."""
    display_font, body_font, font_url = TONE_FONTS[tone]
    return textwrap.dedent(f"""\
    import React from 'react';
    import './design-tokens.css';

    /*
     * {project_name} — {tone} tone
     *
     * Design decisions:
     * - Display font: {display_font}
     * - Body font: {body_font}
     * - Add to index.html <head>:
     *   <link href="{font_url}" rel="stylesheet">
     */

    function App() {{
      return (
        <div className="app" style={{{{
          fontFamily: 'var(--font-body)',
          color: 'var(--color-text)',
          backgroundColor: 'var(--color-surface)',
        }}}}>
          <main style={{{{ minHeight: '80vh', display: 'flex', flexDirection: 'column', justifyContent: 'center', padding: 'var(--space-8) var(--space-6)', maxWidth: '72rem', margin: '0 auto' }}}}>
            <h1 style={{{{ fontFamily: 'var(--font-display)', fontSize: 'var(--text-hero)', lineHeight: 'var(--leading-tight)', letterSpacing: 'var(--tracking-tight)', maxWidth: '18ch' }}}}>
              {project_name}
            </h1>
            <p style={{{{ fontSize: 'var(--text-lg)', color: 'var(--color-muted)', marginTop: 'var(--space-4)', maxWidth: '45ch' }}}}>
              One sentence that says everything.
            </p>
          </main>
        </div>
      );
    }}

    export default App;
    """)


def generate_vue_starter(project_name: str, tone: str, project_type: str) -> str:
    """Generate a starter App.vue for Vue projects."""
    display_font, body_font, font_url = TONE_FONTS[tone]
    return textwrap.dedent(f"""\
    <script setup>
    /*
     * {project_name} — {tone} tone
     *
     * Design decisions:
     * - Display font: {display_font}
     * - Body font: {body_font}
     * - Add to index.html <head>:
     *   <link href="{font_url}" rel="stylesheet">
     */
    </script>

    <template>
      <div class="app">
        <main class="hero">
          <h1 class="hero__headline">{project_name}</h1>
          <p class="hero__subtext">One sentence that says everything.</p>
        </main>
      </div>
    </template>

    <style>
    @import './design-tokens.css';

    .app {{
      font-family: var(--font-body);
      color: var(--color-text);
      background-color: var(--color-surface);
    }}

    .hero {{
      min-height: 80vh;
      display: flex;
      flex-direction: column;
      justify-content: center;
      padding: var(--space-8) var(--space-6);
      max-width: 72rem;
      margin: 0 auto;
    }}

    .hero__headline {{
      font-family: var(--font-display);
      font-size: var(--text-hero);
      line-height: var(--leading-tight);
      letter-spacing: var(--tracking-tight);
      max-width: 18ch;
    }}

    .hero__subtext {{
      font-size: var(--text-lg);
      color: var(--color-muted);
      margin-top: var(--space-4);
      max-width: 45ch;
    }}
    </style>
    """)


def generate_svelte_starter(project_name: str, tone: str, project_type: str) -> str:
    """Generate a starter App.svelte for Svelte projects."""
    display_font, body_font, font_url = TONE_FONTS[tone]
    return textwrap.dedent(f"""\
    <!--
      {project_name} — {tone} tone

      Design decisions:
      - Display font: {display_font}
      - Body font: {body_font}
      - Add to app.html <head>:
        <link href="{font_url}" rel="stylesheet">
    -->

    <main class="hero">
      <h1 class="hero__headline">{project_name}</h1>
      <p class="hero__subtext">One sentence that says everything.</p>
    </main>

    <style>
      @import './design-tokens.css';

      :global(body) {{
        font-family: var(--font-body);
        color: var(--color-text);
        background-color: var(--color-surface);
        margin: 0;
      }}

      .hero {{
        min-height: 80vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding: var(--space-8) var(--space-6);
        max-width: 72rem;
        margin: 0 auto;
      }}

      .hero__headline {{
        font-family: var(--font-display);
        font-size: var(--text-hero);
        line-height: var(--leading-tight);
        letter-spacing: var(--tracking-tight);
        max-width: 18ch;
      }}

      .hero__subtext {{
        font-size: var(--text-lg);
        color: var(--color-muted);
        margin-top: var(--space-4);
        max-width: 45ch;
      }}
    </style>
    """)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a frontend design project with tone-matched defaults.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Available tones:
              brutally-minimal    maximalist-chaos     retro-futuristic
              organic-natural     luxury-editorial     brutalist-raw
              art-deco-geometric  soft-pastel          industrial-utilitarian
              neo-memphis         swiss-modernist      japanese-minimal
              retrofuture-terminal nordic-calm         tokyo-neon
              desert-warmth

            Example:
              python init_frontend.py --type landing-page --tone luxury-editorial --output ./my-project
        """),
    )
    parser.add_argument(
        "--type", required=True, choices=VALID_TYPES,
        help="Project type (landing-page, dashboard, component, poster, web-app)",
    )
    parser.add_argument(
        "--tone", required=True, choices=VALID_TONES,
        help="Aesthetic tone name",
    )
    parser.add_argument(
        "--framework", choices=VALID_FRAMEWORKS, default="html",
        help="Target framework (default: html)",
    )
    parser.add_argument(
        "--output", default=".",
        help="Output directory path (default: current directory)",
    )
    parser.add_argument(
        "--name",
        help="Project name (defaults to output directory name)",
    )

    args = parser.parse_args()

    output_dir = Path(args.output).resolve()
    project_name = args.name or output_dir.name

    # Create directory structure
    dirs = [
        output_dir / "src",
        output_dir / "public",
        output_dir / "assets",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    # 1. Design brief
    brief_path = output_dir / "design-brief.md"
    brief_path.write_text(generate_design_brief(project_name, args.tone, args.framework), encoding="utf-8")
    print(f"  Created {brief_path}")

    # 2. Design tokens
    tokens_path = output_dir / "src" / "design-tokens.css"
    tokens_path.write_text(generate_design_tokens_css(args.tone), encoding="utf-8")
    print(f"  Created {tokens_path}")

    # 3. Starter file
    generators = {
        "html": (generate_html_starter, "index.html"),
        "react": (generate_react_starter, "src/App.tsx"),
        "vue": (generate_vue_starter, "src/App.vue"),
        "svelte": (generate_svelte_starter, "src/App.svelte"),
    }

    gen_func, filename = generators[args.framework]
    starter_path = output_dir / filename
    starter_path.parent.mkdir(parents=True, exist_ok=True)
    starter_path.write_text(gen_func(project_name, args.tone, args.type), encoding="utf-8")
    print(f"  Created {starter_path}")

    print(f"\nProject '{project_name}' scaffolded at {output_dir}")
    print(f"  Tone: {args.tone}")
    print(f"  Framework: {args.framework}")
    print(f"  Type: {args.type}")
    print(f"\nNext steps:")
    print(f"  1. Fill in design-brief.md")
    print(f"  2. Review and customize src/design-tokens.css")
    print(f"  3. Start building from {filename}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
