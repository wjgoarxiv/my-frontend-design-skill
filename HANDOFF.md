# Handoff: frontend-design skill

## What Was Built

A Claude Code skill that produces award-winning, human-quality frontend interfaces while systematically eliminating AI slop aesthetics. The skill combines insights from Anthropic's `frontend-design` SKILL.md and OpenAI's "Designing Delightful Frontends" blog, enhanced with original anti-pattern research and curated design resources.

## How It Was Built

### Phase 0: Research Conference (autoconference-skill)

Three parallel researchers, each using brainstorming + ultrathink internally:

- **Researcher A** (710 lines): Cataloged AI frontend anti-patterns — 8 blacklisted fonts, 11 color patterns, 9-section canonical AI template, 7 CSS class fingerprints, 20+ copy phrases, 5 root causes ranked by impact
- **Researcher B** (2,293 lines): Curated award-winning frontend resources — 24 font pairings across 12 tones, 15 color palettes, 14 motion recipes, 9 layout compositions, 7 texture recipes, 7 "human touch" categories
- **Researcher C** (1,141 lines): Designed SKILL.md architecture — section ordering with line budgets, hybrid instruction style analysis, progressive disclosure architecture, 20-point anti-slop verification rubric, trigger description optimization, slop_checker.py design spec

### Phase 1: SKILL.md

290-line skill definition synthesizing all three researchers' findings. Key innovations:
- Mandatory tone selection before coding (prevents "clean modern" default)
- Concrete blacklists with WHY explanations (not just rules)
- Output-type-specific protocols (landing page vs dashboard vs component vs poster)
- Self-verification litmus test (9-question pre-delivery check)
- Progressive disclosure to 6 reference documents

### Phase 2: Reference Documents (6 files, ~157KB total)

| File | Lines | Content |
|------|-------|---------|
| typography-pairings.md | 873 | 20+ font pairings with Google Fonts imports |
| color-systems.md | 539 | 15+ palettes with CSS custom property blocks |
| motion-recipes.md | ~800 | 12+ recipes with CSS + Framer Motion code |
| anti-slop-checklist.md | 179 | 20-point scoring rubric with PASS/FAIL examples |
| layout-patterns.md | 1,337 | 9 layout wireframes with CSS Grid code |
| background-textures.md | ~400 | SVG/CSS texture recipes |

### Phase 3: Scripts & Assets

- `slop_checker.py` (491 lines) — Static analysis detecting 6 categories of AI slop. Verified: scaffolded HTML passes with 7/7 PASS.
- `init_frontend.py` (866 lines) — Scaffolding with 16 tones, 4 frameworks, 5 project types
- `design-brief-template.md` — Pre-flight checklist for design thinking
- `design-tokens.css` — Starter CSS custom properties (warm editorial example)
- `evals.json` — 6 test scenarios for skill-creator workflow

### Phase 4: Polish

- README.md — Stargazing-style centered layout with badges, comparison tables, ASCII pipeline diagram
- cover.png — 2560x1280 deep black + amber/teal/rose blobs, film grain, rounded corners
- generate_cover.py — PIL+NumPy cover generator

## Key Design Decisions

1. **Blacklist-first, not whitelist-first**: Telling Claude what NOT to do is more effective than describing what to do. LLMs have strong default biases — explicit blacklists with WHY explanations break those defaults.

2. **Mandatory tone selection**: The #1 anti-slop mechanism. Forcing a named aesthetic direction (e.g., "luxury editorial") prevents convergence to the statistical mean of training data.

3. **Progressive disclosure**: SKILL.md stays at 290 lines (under 500 budget). Deep resources live in references/ and are loaded only when needed. This keeps context window usage efficient.

4. **Hybrid instruction style**: Prescriptive blacklists for what to avoid + generative principles for what to create. Neither pure prescriptive nor pure generative works alone.

5. **Automated verification pipeline**: slop_checker.py provides mechanical verification that the 20-point rubric can't — specific hex code detection, font family scanning, CSS class pattern matching.

## What's Left

- [ ] Run full `/skill-creator` eval loop (evals.json is ready, needs with-skill + baseline comparison runs)
- [ ] Description optimization (20 trigger eval queries for fine-tuning)
- [ ] README-Ko-KR.md (Korean translation)
- [ ] Worked examples in `examples/` directory (landing page + dashboard with screenshots)
- [ ] Comparison figures (before/after with-skill vs without-skill)

## File Inventory

```
my-frontend-design-skill/
├── README.md                          (178 lines)
├── SKILL.md                           (290 lines)
├── HANDOFF.md                         (this file)
├── LICENSE                            (MIT)
├── .gitignore
├── cover.png                          (2560x1280)
├── generate_cover.py                  (184 lines)
├── scripts/
│   ├── init_frontend.py               (866 lines, 16 tones, 4 frameworks)
│   └── slop_checker.py                (491 lines, 6 detection categories)
├── assets/
│   ├── design-brief-template.md       (41 lines)
│   └── design-tokens.css              (212 lines)
├── references/
│   ├── typography-pairings.md         (873 lines, 20+ pairings)
│   ├── color-systems.md              (539 lines, 15+ palettes)
│   ├── motion-recipes.md             (~800 lines, 12+ recipes)
│   ├── anti-slop-checklist.md        (179 lines, 20-point rubric)
│   ├── layout-patterns.md            (1337 lines, 9 wireframes)
│   └── background-textures.md        (~400 lines, 7 recipes)
├── evals/
│   └── evals.json                     (6 test scenarios)
└── .omc/
    └── research/conference/           (researcher logs + conference artifacts)
```
