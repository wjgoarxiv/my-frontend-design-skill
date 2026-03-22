<div align="center">

<img src="cover.png" alt="frontend-design skill cover" width="800" />

# frontend-design

*Award-winning frontend interfaces that look human-designed. Because they are.*

[Features](#features) | [Quick Start](#quick-start) | [Usage](#usage) | [How It Works](#how-it-works) | [Anti-Slop Checklist](#the-anti-slop-philosophy)

</div>

---

> **Note:** This skill produces frontends that are **indistinguishable from expensive agency work**. It enforces bold aesthetic choices, distinctive typography, intentional motion, and atmospheric depth — while systematically eliminating the visual signatures of AI-generated design (generic fonts, purple gradients, symmetric card grids, cookie-cutter SaaS layouts).

## Features

- **Anti-Slop Manifesto** — Concrete blacklists of fonts (Inter, Roboto, Poppins...), colors (#6366f1, purple gradients), layouts (3-column card grids), animations (fade-in-up on everything), and copy ("Revolutionize your workflow") that produce instantly recognizable AI output
- **Mandatory Tone Selection** — Forces a bold aesthetic direction (brutalist, luxury editorial, retro-futuristic, etc.) before any code is written — prevents convergence to "clean modern" defaults
- **20+ Curated Font Pairings** — Distinctive typography organized by aesthetic tone with copy-paste Google Fonts imports and CSS snippets
- **15+ Non-Cliche Color Palettes** — CSS custom property blocks ready to paste, organized by mood — from warm editorial to neon brutalist
- **12+ Motion Recipes** — Hero entrances, scroll-linked effects, hover interactions with both CSS-only and Framer Motion implementations
- **Output Type Protocols** — Specific structural rules for landing pages (Hero->Support->Detail->CTA), dashboards (Linear-style restraint), components (atomic tokens), posters, and web apps
- **Automated Slop Detection** — `slop_checker.py` scans generated HTML/CSS for AI aesthetic patterns and reports PASS/WARN/FAIL with line numbers
- **Project Scaffolding** — `init_frontend.py` generates tone-matched starter projects with the right fonts, colors, and structure pre-configured

## Quick Start

### Copy-Paste Install

```bash
# Clone into your Claude Code skills directory
git clone https://github.com/anthropics/skills.git
cp -r skills/frontend-design ~/.claude/skills/frontend-design
```

### Manual Install

1. Copy the `SKILL.md` file to your Claude Code skills directory
2. Copy the `references/` directory alongside it
3. Optionally copy `scripts/` for scaffolding and slop checking

### Other Tools

| Tool | Install Method |
|------|---------------|
| Claude Code | Copy to `~/.claude/skills/frontend-design/` |
| Claude.ai Projects | Upload `SKILL.md` + `references/` as project knowledge |
| Other AI tools | Use `SKILL.md` as system prompt context |

## Usage

### Basic: Landing Page

```
Create a landing page for my artisan coffee subscription service.
```

The skill automatically selects a bold tone (e.g., luxury editorial), chooses distinctive typography, and produces a full-bleed hero with atmospheric depth — not a generic SaaS template.

### Dashboard

```
Build a project management dashboard with a minimal, Linear-inspired aesthetic.
```

Produces a sidebar+main layout with calm surface hierarchy, dense but readable data display, and minimal color palette.

### Brutalist Component Library

```
Design a React component library with a brutalist aesthetic for a developer tools brand.
```

Generates components with monospace fonts, high-contrast colors, solid borders, and raw industrial feel — with design tokens as CSS custom properties.

### Scaffolding

```bash
python scripts/init_frontend.py \
  --type landing-page \
  --tone luxury-editorial \
  --framework html \
  --output ./my-project
```

Generates a starter project with tone-matched fonts, colors, and structure.

### Slop Check

```bash
python scripts/slop_checker.py output.html
```

```
=== SLOP CHECK: output.html ===

TYPOGRAPHY
  PASS  No blacklisted display fonts detected
COLOR
  PASS  No blacklisted hex colors detected
LAYOUT
  PASS  No symmetric 3-column card grid detected
ANIMATION
  PASS  No animation uniformity issues detected
COPY
  PASS  No blacklisted AI copy phrases detected

=== RESULT: 0 FAIL, 0 WARN, 7 PASS ===
Overall: PASS
```

## How It Works

```
User Request
     |
     v
+------------------+
| DESIGN THINKING  |  Purpose -> Audience -> Tone -> Constraints -> Differentiation
| (mandatory)      |  "If you can't name the tone in two words, you haven't decided"
+--------+---------+
         |
         v
+------------------+
| ANTI-SLOP CHECK  |  Blacklisted fonts? Colors? Layouts? Copy? Animations?
| (pre-flight)     |  Any match -> reject and choose alternatives
+--------+---------+
         |
         v
+------------------+
| RESOURCE LOOKUP  |  references/typography-pairings.md -> font pairing
| (progressive)    |  references/color-systems.md -> palette
|                  |  references/motion-recipes.md -> animations
|                  |  references/layout-patterns.md -> wireframe
+--------+---------+
         |
         v
+------------------+
| IMPLEMENTATION   |  HTML/CSS, React, Vue, or Svelte
| (production)     |  CSS custom properties, responsive, accessible
+--------+---------+
         |
         v
+------------------+
| VERIFICATION     |  20-point anti-slop rubric self-check
| (litmus test)    |  slop_checker.py automated scan
+------------------+
         |
         v
     Delivery
```

## Output Types

| Type | Structure | Key Principles |
|------|-----------|----------------|
| **Landing Page** | Hero -> Support -> Detail -> CTA (4 sections, NOT 9) | Full-bleed hero, brand prominence, single focal point |
| **Dashboard** | Sidebar + Main + Inspector | Linear-style restraint, dense data, minimal color |
| **Component** | Tokens -> Elements -> Components | Atomic design, dark+light variants, CSS variables |
| **Poster** | Single focal composition | 100px+ headlines, dramatic scale, digital poster feel |
| **Web App** | Functional layout with state awareness | Keyboard-first, clear hierarchy, visible states |

## The Anti-Slop Philosophy

Current AI-generated frontends share recognizable visual signatures that professionals can spot in 0.5 seconds:

| Category | AI Default | What We Do Instead |
|----------|-----------|-------------------|
| **Fonts** | Inter, Roboto, Poppins | Distinctive display + body pairings by aesthetic tone |
| **Colors** | #6366f1 purple on white | Curated palettes with atmospheric depth |
| **Layouts** | 3-column card grids | Asymmetric compositions with grid-breaking elements |
| **Motion** | fade-in-up on everything | 2-3 intentional, high-impact animations |
| **Copy** | "Revolutionize your workflow" | Headlines that carry specific meaning |
| **Components** | rounded-xl shadow-lg cards | Cards only when interaction requires them |

**Root cause:** LLMs generate the statistical average of the internet. Tailwind tutorials, SaaS templates, and GitHub repos use ~10 design patterns that dominate training data. This skill breaks that convergence by providing concrete alternatives and mechanical verification.

## Requirements

| Dependency | Required? | Purpose |
|-----------|-----------|---------|
| Claude Code | Yes | Skill execution environment |
| Python 3.8+ | Optional | `slop_checker.py` and `init_frontend.py` |
| Pillow + NumPy | Optional | `generate_cover.py` only |
| Google Fonts | Recommended | Free, distinctive typefaces via CDN |
| Framer Motion | Optional | React animation recipes |

## Contributing

1. Fork the repository
2. Add new font pairings, color palettes, or motion recipes to `references/`
3. Add test scenarios to `evals/evals.json`
4. Run `slop_checker.py` against your examples
5. Submit a pull request

## License

[MIT](LICENSE)

---

<div align="center">

*Built with the conviction that AI can produce frontends worthy of a designer's portfolio — if you tell it exactly what NOT to do.*

</div>
