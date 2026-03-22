# Motion Recipes Reference

Production-ready motion patterns for frontend design. Every recipe includes complete CSS-only and Framer Motion (React) implementations, usage guidance, and anti-patterns.

---

## Quick Reference Table

| ID | Name | Category | Complexity | Best For |
|----|------|----------|-----------|----------|
| M1 | Staggered Text Entrance | Hero Entrance | Low | Landing pages, editorial heroes |
| M2 | Scale Fade Entrance | Hero Entrance | Low | Product pages, SaaS heroes |
| M3 | Clip-Path Wipe | Hero Entrance | Medium | Portfolio sites, dramatic reveals |
| M4 | Scroll Reveal (Fade + Translate) | Scroll-Linked | Low | Section entrances, cards |
| M5 | Clip-Path Scroll Reveal | Scroll-Linked | Medium | Image galleries, editorial |
| M6 | Sticky Parallax | Scroll-Linked | Medium | Storytelling, case studies |
| M7 | Scroll Progress Bar | Scroll-Linked | Low | Long-form articles, docs |
| M8 | Magnetic Cursor | Hover/Reveal | Medium | Buttons, interactive elements |
| M9 | Card Perspective Tilt | Hover/Reveal | Medium | Product cards, portfolio items |
| M10 | Underline Expand | Hover/Reveal | Low | Navigation links, text links |
| M11 | Image Zoom Reveal | Hover/Reveal | Low | Galleries, card grids |
| M12 | Cross-Fade Page Transition | Page Transition | Medium | Multi-page apps |
| M13 | Slide with Spring Physics | Page Transition | Medium | Mobile-feel apps, wizards |

---

## Shared Easing Reference

These easing curves appear throughout the recipes. Define them once in your project.

```css
:root {
  /* Expo out -- smooth deceleration, the workhorse easing */
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);

  /* Expo in-out -- smooth both ends, good for symmetrical transitions */
  --ease-in-out-expo: cubic-bezier(0.76, 0, 0.24, 1);

  /* Spring-like overshoot */
  --ease-out-back: cubic-bezier(0.34, 1.56, 0.64, 1);

  /* Standard ease for subtle motion */
  --ease-standard: cubic-bezier(0.4, 0, 0.2, 1);
}
```

```typescript
// Framer Motion easing presets
export const easing = {
  expoOut: [0.16, 1, 0.3, 1] as const,
  expoInOut: [0.76, 0, 0.24, 1] as const,
  outBack: [0.34, 1.56, 0.64, 1] as const,
  standard: [0.4, 0, 0.2, 1] as const,
};
```

---

## HERO ENTRANCE

### M1 -- Staggered Text Entrance

**Category:** Hero Entrance
**When to use:** Landing page hero sections, editorial headlines where each word deserves attention.
**When NOT to use:** Content-heavy pages where the user wants to read immediately. Above-the-fold content that must be visible on slow connections (users see empty space during animation).

#### CSS Implementation

```css
/* Container */
.hero-stagger {
  overflow: hidden;
}

/* Each word wrapped in a span */
.hero-word {
  display: inline-block;
  opacity: 0;
  transform: translateY(40px);
  animation: wordEnter 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

.hero-word:nth-child(1) { animation-delay: 0ms; }
.hero-word:nth-child(2) { animation-delay: 80ms; }
.hero-word:nth-child(3) { animation-delay: 160ms; }
.hero-word:nth-child(4) { animation-delay: 240ms; }
.hero-word:nth-child(5) { animation-delay: 320ms; }
.hero-word:nth-child(6) { animation-delay: 400ms; }

@keyframes wordEnter {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Reduced motion: show immediately */
@media (prefers-reduced-motion: reduce) {
  .hero-word {
    animation: none;
    opacity: 1;
    transform: none;
  }
}
```

**HTML structure:**
```html
<h1 class="hero-stagger">
  <span class="hero-word">Design</span>
  <span class="hero-word">without</span>
  <span class="hero-word">compromise.</span>
</h1>
```

#### Framer Motion Implementation

```tsx
import { motion } from 'framer-motion';

const containerVariants = {
  hidden: {},
  visible: {
    transition: {
      staggerChildren: 0.08,
      delayChildren: 0.1,
    },
  },
};

const wordVariants = {
  hidden: { opacity: 0, y: 40 },
  visible: {
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.6,
      ease: [0.16, 1, 0.3, 1],
    },
  },
};

interface StaggeredTextProps {
  text: string;
  className?: string;
}

function StaggeredText({ text, className }: StaggeredTextProps) {
  const words = text.split(' ');

  return (
    <motion.h1
      className={className}
      variants={containerVariants}
      initial="hidden"
      animate="visible"
    >
      {words.map((word, i) => (
        <motion.span
          key={i}
          variants={wordVariants}
          style={{ display: 'inline-block', marginRight: '0.25em' }}
        >
          {word}
        </motion.span>
      ))}
    </motion.h1>
  );
}

export default StaggeredText;
```

---

### M2 -- Scale Fade Entrance

**Category:** Hero Entrance
**When to use:** Full hero sections with multiple child elements (heading, subtext, CTA). Product launch pages.
**When NOT to use:** Pages that need instant readability. Repeat visits where the animation becomes tedious (consider `sessionStorage` to skip on return visits).

#### CSS Implementation

```css
.hero-fade {
  opacity: 0;
  transform: translateY(60px) scale(0.97);
  animation: heroFadeIn 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.1s forwards;
}

.hero-fade > * {
  opacity: 0;
  transform: translateY(30px);
}

.hero-fade > *:nth-child(1) {
  animation: childFadeIn 0.6s cubic-bezier(0.16, 1, 0.3, 1) 0.3s forwards;
}
.hero-fade > *:nth-child(2) {
  animation: childFadeIn 0.6s cubic-bezier(0.16, 1, 0.3, 1) 0.45s forwards;
}
.hero-fade > *:nth-child(3) {
  animation: childFadeIn 0.6s cubic-bezier(0.16, 1, 0.3, 1) 0.6s forwards;
}

@keyframes heroFadeIn {
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

@keyframes childFadeIn {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-fade,
  .hero-fade > * {
    animation: none;
    opacity: 1;
    transform: none;
  }
}
```

#### Framer Motion Implementation

```tsx
import { motion } from 'framer-motion';

const heroVariants = {
  hidden: { opacity: 0, y: 60, scale: 0.97 },
  visible: {
    opacity: 1,
    y: 0,
    scale: 1,
    transition: {
      duration: 0.8,
      ease: [0.16, 1, 0.3, 1],
      staggerChildren: 0.12,
    },
  },
};

const itemVariants = {
  hidden: { opacity: 0, y: 30 },
  visible: {
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.6,
      ease: [0.16, 1, 0.3, 1],
    },
  },
};

function HeroSection() {
  return (
    <motion.section
      variants={heroVariants}
      initial="hidden"
      animate="visible"
    >
      <motion.h1 variants={itemVariants}>Headline</motion.h1>
      <motion.p variants={itemVariants}>Supporting text</motion.p>
      <motion.button variants={itemVariants}>Get Started</motion.button>
    </motion.section>
  );
}

export default HeroSection;
```

---

### M3 -- Clip-Path Wipe

**Category:** Hero Entrance
**When to use:** Portfolio heroes, dramatic image reveals, editorial feature images.
**When NOT to use:** Mobile-first designs where clip-path performance is inconsistent on older devices. Content that must be immediately readable.

#### CSS Implementation

```css
.clip-wipe {
  clip-path: inset(0 100% 0 0);
  animation: clipWipeIn 0.9s cubic-bezier(0.76, 0, 0.24, 1) 0.2s forwards;
}

/* Variants: wipe from different directions */
.clip-wipe--left   { clip-path: inset(0 0 0 100%); }
.clip-wipe--top    { clip-path: inset(100% 0 0 0); }
.clip-wipe--bottom { clip-path: inset(0 0 100% 0); }

@keyframes clipWipeIn {
  to {
    clip-path: inset(0 0% 0 0);
  }
}

/* Direction-specific end states */
.clip-wipe--left  { animation-name: clipWipeInLeft; }
.clip-wipe--top   { animation-name: clipWipeInTop; }
.clip-wipe--bottom{ animation-name: clipWipeInBottom; }

@keyframes clipWipeInLeft {
  to { clip-path: inset(0 0 0 0%); }
}
@keyframes clipWipeInTop {
  to { clip-path: inset(0% 0 0 0); }
}
@keyframes clipWipeInBottom {
  to { clip-path: inset(0 0 0% 0); }
}

@media (prefers-reduced-motion: reduce) {
  .clip-wipe,
  .clip-wipe--left,
  .clip-wipe--top,
  .clip-wipe--bottom {
    animation: none;
    clip-path: none;
  }
}
```

#### Framer Motion Implementation

```tsx
import { motion } from 'framer-motion';

type Direction = 'right' | 'left' | 'top' | 'bottom';

const clipPaths: Record<Direction, { initial: string; animate: string }> = {
  right:  { initial: 'inset(0 100% 0 0)', animate: 'inset(0 0% 0 0)' },
  left:   { initial: 'inset(0 0 0 100%)', animate: 'inset(0 0 0 0%)' },
  top:    { initial: 'inset(100% 0 0 0)', animate: 'inset(0% 0 0 0)' },
  bottom: { initial: 'inset(0 0 100% 0)', animate: 'inset(0 0 0% 0)' },
};

interface ClipWipeProps {
  children: React.ReactNode;
  direction?: Direction;
  delay?: number;
}

function ClipWipe({ children, direction = 'right', delay = 0.2 }: ClipWipeProps) {
  const paths = clipPaths[direction];

  return (
    <motion.div
      initial={{ clipPath: paths.initial }}
      animate={{ clipPath: paths.animate }}
      transition={{
        duration: 0.9,
        ease: [0.76, 0, 0.24, 1],
        delay,
      }}
    >
      {children}
    </motion.div>
  );
}

export default ClipWipe;
```

---

## SCROLL-LINKED

### M4 -- Scroll Reveal (Fade + Translate)

**Category:** Scroll-Linked
**When to use:** Section entrances, card grids, any content below the fold. The most versatile scroll animation.
**When NOT to use:** Navigation elements, headers, footers -- anything the user needs immediately.

#### CSS Implementation (Scroll-Driven Animation API)

```css
/* Modern: CSS scroll-driven animations (Chrome 115+, no JS needed) */
@keyframes revealUp {
  from {
    opacity: 0;
    transform: translateY(48px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.scroll-reveal {
  animation: revealUp linear both;
  animation-timeline: view();
  animation-range: entry 0% entry 40%;
}

/* Reduced motion override */
@media (prefers-reduced-motion: reduce) {
  .scroll-reveal {
    animation: none;
    opacity: 1;
    transform: none;
  }
}
```

#### CSS Implementation (Intersection Observer Fallback)

```css
/* Fallback for browsers without scroll-driven animation support */
.scroll-reveal-io {
  opacity: 0;
  transform: translateY(48px);
  transition: opacity 0.7s cubic-bezier(0.16, 1, 0.3, 1),
              transform 0.7s cubic-bezier(0.16, 1, 0.3, 1);
}

.scroll-reveal-io.is-visible {
  opacity: 1;
  transform: translateY(0);
}

@media (prefers-reduced-motion: reduce) {
  .scroll-reveal-io {
    opacity: 1;
    transform: none;
    transition: none;
  }
}
```

```javascript
// Minimal Intersection Observer setup
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0, rootMargin: '-100px 0px' }
);

document.querySelectorAll('.scroll-reveal-io').forEach((el) => {
  observer.observe(el);
});
```

#### Framer Motion Implementation

```tsx
import { motion, useInView } from 'framer-motion';
import { useRef } from 'react';

interface ScrollRevealProps {
  children: React.ReactNode;
  className?: string;
  delay?: number;
}

function ScrollReveal({ children, className, delay = 0 }: ScrollRevealProps) {
  const ref = useRef<HTMLDivElement>(null);
  const isInView = useInView(ref, { once: true, margin: '-100px 0px' });

  return (
    <motion.div
      ref={ref}
      className={className}
      initial={{ opacity: 0, y: 48 }}
      animate={isInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 48 }}
      transition={{
        duration: 0.7,
        ease: [0.16, 1, 0.3, 1],
        delay,
      }}
    >
      {children}
    </motion.div>
  );
}

export default ScrollReveal;
```

---

### M5 -- Clip-Path Scroll Reveal

**Category:** Scroll-Linked
**When to use:** Image reveals in editorial layouts, portfolio galleries, dramatic section transitions.
**When NOT to use:** Text content (clip-path hides content from screen readers during animation). Pages where images must be immediately visible for context.

#### CSS Implementation

```css
@keyframes clipReveal {
  from {
    clip-path: inset(100% 0 0 0);
    opacity: 0;
  }
  to {
    clip-path: inset(0% 0 0 0);
    opacity: 1;
  }
}

.clip-scroll-reveal {
  animation: clipReveal 0.9s cubic-bezier(0.16, 1, 0.3, 1) both;
  animation-timeline: view();
  animation-range: entry 0% entry 50%;
}

/* Horizontal wipe variant */
.clip-scroll-reveal--horizontal {
  animation-name: clipRevealHorizontal;
}

@keyframes clipRevealHorizontal {
  from {
    clip-path: inset(0 100% 0 0);
    opacity: 0;
  }
  to {
    clip-path: inset(0 0% 0 0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .clip-scroll-reveal,
  .clip-scroll-reveal--horizontal {
    animation: none;
    clip-path: none;
    opacity: 1;
  }
}
```

#### Framer Motion Implementation

```tsx
import { motion, useInView } from 'framer-motion';
import { useRef } from 'react';

interface ClipScrollRevealProps {
  children: React.ReactNode;
  direction?: 'up' | 'right';
}

function ClipScrollReveal({ children, direction = 'up' }: ClipScrollRevealProps) {
  const ref = useRef<HTMLDivElement>(null);
  const isInView = useInView(ref, { once: true, margin: '-80px 0px' });

  const clipPaths = {
    up: {
      hidden: 'inset(100% 0 0 0)',
      visible: 'inset(0% 0 0 0)',
    },
    right: {
      hidden: 'inset(0 100% 0 0)',
      visible: 'inset(0 0% 0 0)',
    },
  };

  const paths = clipPaths[direction];

  return (
    <motion.div
      ref={ref}
      initial={{ clipPath: paths.hidden, opacity: 0 }}
      animate={
        isInView
          ? { clipPath: paths.visible, opacity: 1 }
          : { clipPath: paths.hidden, opacity: 0 }
      }
      transition={{
        duration: 0.9,
        ease: [0.16, 1, 0.3, 1],
      }}
    >
      {children}
    </motion.div>
  );
}

export default ClipScrollReveal;
```

---

### M6 -- Sticky Parallax

**Category:** Scroll-Linked
**When to use:** Storytelling sections, case studies, product feature tours. Content that benefits from a fixed visual with changing narrative.
**When NOT to use:** Short pages, mobile-first designs (sticky sections consume significant vertical space), pages with many interactive elements.

#### CSS Implementation

```css
.sticky-parallax {
  position: relative;
  /* Height = number of text panels * 100vh */
  height: 400vh;
}

.sticky-parallax__visual {
  position: sticky;
  top: 0;
  height: 100vh;
  width: 100%;
  overflow: hidden;
  z-index: 1;
}

.sticky-parallax__visual img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.sticky-parallax__content {
  position: relative;
  z-index: 2;
  margin-top: -100vh;
  pointer-events: none;
}

.sticky-parallax__panel {
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding: 0 8%;
  pointer-events: auto;
}

.sticky-parallax__panel-inner {
  max-width: 480px;
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(8px);
  padding: 48px;
  border-radius: 8px;
}

@media (max-width: 768px) {
  .sticky-parallax { height: 300vh; }
  .sticky-parallax__panel { justify-content: center; padding: 0 5%; }
  .sticky-parallax__panel-inner { max-width: 100%; }
}
```

#### Framer Motion Implementation

```tsx
import { motion, useScroll, useTransform } from 'framer-motion';
import { useRef } from 'react';

interface ParallaxPanel {
  title: string;
  body: string;
}

interface StickyParallaxProps {
  imageSrc: string;
  imageAlt: string;
  panels: ParallaxPanel[];
}

function StickyParallax({ imageSrc, imageAlt, panels }: StickyParallaxProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const { scrollYProgress } = useScroll({
    target: containerRef,
    offset: ['start start', 'end end'],
  });

  // Slow parallax on the image
  const imageY = useTransform(scrollYProgress, [0, 1], ['0%', '20%']);
  const imageScale = useTransform(scrollYProgress, [0, 1], [1, 1.15]);

  return (
    <div
      ref={containerRef}
      style={{ position: 'relative', height: `${panels.length * 100}vh` }}
    >
      {/* Sticky visual */}
      <div
        style={{
          position: 'sticky',
          top: 0,
          height: '100vh',
          overflow: 'hidden',
        }}
      >
        <motion.img
          src={imageSrc}
          alt={imageAlt}
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
            y: imageY,
            scale: imageScale,
          }}
        />
      </div>

      {/* Text panels */}
      <div style={{ position: 'relative', marginTop: '-100vh', zIndex: 2 }}>
        {panels.map((panel, i) => (
          <ParallaxTextPanel key={i} index={i} total={panels.length} {...panel} />
        ))}
      </div>
    </div>
  );
}

function ParallaxTextPanel({
  title,
  body,
  index,
  total,
}: ParallaxPanel & { index: number; total: number }) {
  const ref = useRef<HTMLDivElement>(null);

  return (
    <div
      ref={ref}
      style={{
        height: '100vh',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'flex-end',
        padding: '0 8%',
      }}
    >
      <motion.div
        initial={{ opacity: 0, y: 40 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: false, amount: 0.5 }}
        transition={{ duration: 0.6, ease: [0.16, 1, 0.3, 1] }}
        style={{
          maxWidth: 480,
          background: 'rgba(255,255,255,0.92)',
          backdropFilter: 'blur(8px)',
          padding: 48,
          borderRadius: 8,
        }}
      >
        <p style={{ fontSize: 12, letterSpacing: '0.15em', textTransform: 'uppercase', opacity: 0.5 }}>
          {String(index + 1).padStart(2, '0')} / {String(total).padStart(2, '0')}
        </p>
        <h3>{title}</h3>
        <p>{body}</p>
      </motion.div>
    </div>
  );
}

export default StickyParallax;
```

---

### M7 -- Scroll Progress Bar

**Category:** Scroll-Linked
**When to use:** Long-form articles, documentation pages, reading-heavy content where the user benefits from knowing their position.
**When NOT to use:** Short pages, dashboards, app-like interfaces where scroll depth is irrelevant.

#### CSS Implementation (Scroll-Driven Animation API)

```css
@keyframes scaleProgress {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}

.scroll-progress {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  background: var(--color-accent, #2563EB);
  transform-origin: left center;
  animation: scaleProgress linear;
  animation-timeline: scroll(root block);
  z-index: 9999;
}

/* Optional: gradient variant */
.scroll-progress--gradient {
  background: linear-gradient(90deg, var(--color-accent, #2563EB), var(--color-accent-alt, #059669));
}

@media (prefers-reduced-motion: reduce) {
  .scroll-progress {
    animation: none;
    transform: scaleX(1);
    opacity: 0.3;
  }
}
```

**HTML:**
```html
<div class="scroll-progress" aria-hidden="true"></div>
```

#### Framer Motion Implementation

```tsx
import { motion, useScroll, useSpring } from 'framer-motion';

function ScrollProgressBar() {
  const { scrollYProgress } = useScroll();
  const scaleX = useSpring(scrollYProgress, {
    stiffness: 100,
    damping: 30,
    restDelta: 0.001,
  });

  return (
    <motion.div
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        height: 3,
        background: 'var(--color-accent, #2563EB)',
        transformOrigin: 'left',
        scaleX,
        zIndex: 9999,
      }}
      aria-hidden="true"
    />
  );
}

export default ScrollProgressBar;
```

---

## HOVER / REVEAL

### M8 -- Magnetic Cursor

**Category:** Hover/Reveal
**When to use:** Primary CTA buttons, featured interactive elements, portfolio hover states. Creates a premium, agency-quality feel.
**When NOT to use:** Every button on the page (reserve for 1-3 key elements). Mobile (no hover). Accessibility-critical interfaces (magnetic effect can confuse motor-impaired users).

#### CSS + JavaScript Implementation

```css
.magnetic-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 16px 32px;
  border: 2px solid currentColor;
  background: transparent;
  cursor: pointer;
  transition: transform 0.15s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Inner text follows with slight delay for elastic feel */
.magnetic-btn__text {
  display: inline-block;
  transition: transform 0.15s cubic-bezier(0.16, 1, 0.3, 1);
}
```

```javascript
document.querySelectorAll('.magnetic-btn').forEach((btn) => {
  const text = btn.querySelector('.magnetic-btn__text');
  const strength = 0.3;       // button pull strength
  const textStrength = 0.15;  // inner text pull (less = elastic lag)

  btn.addEventListener('mousemove', (e) => {
    const rect = btn.getBoundingClientRect();
    const x = e.clientX - rect.left - rect.width / 2;
    const y = e.clientY - rect.top - rect.height / 2;

    btn.style.transform = `translate(${x * strength}px, ${y * strength}px)`;
    if (text) {
      text.style.transform = `translate(${x * textStrength}px, ${y * textStrength}px)`;
    }
  });

  btn.addEventListener('mouseleave', () => {
    btn.style.transform = 'translate(0, 0)';
    btn.style.transition = 'transform 0.5s cubic-bezier(0.16, 1, 0.3, 1)';
    if (text) {
      text.style.transform = 'translate(0, 0)';
      text.style.transition = 'transform 0.5s cubic-bezier(0.16, 1, 0.3, 1)';
    }
  });

  btn.addEventListener('mouseenter', () => {
    btn.style.transition = 'transform 0.15s cubic-bezier(0.16, 1, 0.3, 1)';
    if (text) {
      text.style.transition = 'transform 0.15s cubic-bezier(0.16, 1, 0.3, 1)';
    }
  });
});
```

**HTML:**
```html
<button class="magnetic-btn">
  <span class="magnetic-btn__text">Explore Work</span>
</button>
```

#### Framer Motion Implementation

```tsx
import { motion, useMotionValue, useSpring } from 'framer-motion';
import { useRef } from 'react';

interface MagneticButtonProps {
  children: React.ReactNode;
  className?: string;
  strength?: number;
}

function MagneticButton({ children, className, strength = 0.3 }: MagneticButtonProps) {
  const ref = useRef<HTMLButtonElement>(null);
  const x = useMotionValue(0);
  const y = useMotionValue(0);

  const springX = useSpring(x, { stiffness: 300, damping: 20 });
  const springY = useSpring(y, { stiffness: 300, damping: 20 });

  const handleMouseMove = (e: React.MouseEvent) => {
    if (!ref.current) return;
    const rect = ref.current.getBoundingClientRect();
    const dx = e.clientX - rect.left - rect.width / 2;
    const dy = e.clientY - rect.top - rect.height / 2;
    x.set(dx * strength);
    y.set(dy * strength);
  };

  const handleMouseLeave = () => {
    x.set(0);
    y.set(0);
  };

  return (
    <motion.button
      ref={ref}
      className={className}
      style={{ x: springX, y: springY }}
      onMouseMove={handleMouseMove}
      onMouseLeave={handleMouseLeave}
    >
      {children}
    </motion.button>
  );
}

export default MagneticButton;
```

---

### M9 -- Card Perspective Tilt

**Category:** Hover/Reveal
**When to use:** Product cards, portfolio project cards, featured content cards. Creates depth and interactivity.
**When NOT to use:** Card grids with many items (too much motion). Text-heavy cards where readability matters more than delight. Mobile devices.

#### CSS + JavaScript Implementation

```css
.tilt-card {
  perspective: 1000px;
}

.tilt-card__inner {
  transition: transform 0.15s ease-out;
  transform-style: preserve-3d;
  will-change: transform;
}

.tilt-card__inner:hover {
  /* Default hover without JS: subtle fixed tilt */
  transform: rotateY(-5deg) rotateX(5deg);
}

/* Shine overlay */
.tilt-card__shine {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    135deg,
    rgba(255, 255, 255, 0) 0%,
    rgba(255, 255, 255, 0.1) 50%,
    rgba(255, 255, 255, 0) 100%
  );
  opacity: 0;
  transition: opacity 0.3s ease;
  pointer-events: none;
  border-radius: inherit;
}

.tilt-card__inner:hover .tilt-card__shine {
  opacity: 1;
}
```

```javascript
document.querySelectorAll('.tilt-card').forEach((card) => {
  const inner = card.querySelector('.tilt-card__inner');
  const maxTilt = 12; // degrees

  card.addEventListener('mousemove', (e) => {
    const rect = card.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width;
    const y = (e.clientY - rect.top) / rect.height;

    const tiltX = (0.5 - y) * maxTilt;
    const tiltY = (x - 0.5) * maxTilt;

    inner.style.transform = `perspective(1000px) rotateX(${tiltX}deg) rotateY(${tiltY}deg) scale3d(1.02, 1.02, 1.02)`;
  });

  card.addEventListener('mouseleave', () => {
    inner.style.transform = 'perspective(1000px) rotateX(0) rotateY(0) scale3d(1, 1, 1)';
    inner.style.transition = 'transform 0.5s cubic-bezier(0.16, 1, 0.3, 1)';
  });

  card.addEventListener('mouseenter', () => {
    inner.style.transition = 'transform 0.15s ease-out';
  });
});
```

#### Framer Motion Implementation

```tsx
import { motion, useMotionValue, useSpring, useTransform } from 'framer-motion';
import { useRef } from 'react';

interface TiltCardProps {
  children: React.ReactNode;
  className?: string;
  maxTilt?: number;
}

function TiltCard({ children, className, maxTilt = 12 }: TiltCardProps) {
  const ref = useRef<HTMLDivElement>(null);

  const mouseX = useMotionValue(0.5);
  const mouseY = useMotionValue(0.5);

  const rotateX = useSpring(useTransform(mouseY, [0, 1], [maxTilt, -maxTilt]), {
    stiffness: 300,
    damping: 30,
  });
  const rotateY = useSpring(useTransform(mouseX, [0, 1], [-maxTilt, maxTilt]), {
    stiffness: 300,
    damping: 30,
  });

  const handleMouseMove = (e: React.MouseEvent) => {
    if (!ref.current) return;
    const rect = ref.current.getBoundingClientRect();
    mouseX.set((e.clientX - rect.left) / rect.width);
    mouseY.set((e.clientY - rect.top) / rect.height);
  };

  const handleMouseLeave = () => {
    mouseX.set(0.5);
    mouseY.set(0.5);
  };

  return (
    <motion.div
      ref={ref}
      className={className}
      style={{
        perspective: 1000,
        rotateX,
        rotateY,
        transformStyle: 'preserve-3d',
      }}
      onMouseMove={handleMouseMove}
      onMouseLeave={handleMouseLeave}
      whileHover={{ scale: 1.02 }}
      transition={{ scale: { duration: 0.2 } }}
    >
      {children}
    </motion.div>
  );
}

export default TiltCard;
```

---

### M10 -- Underline Expand

**Category:** Hover/Reveal
**When to use:** Navigation links, text links in body copy, footer links. Replaces the default browser underline with something intentional.
**When NOT to use:** Links that already have strong visual indicators (buttons, cards). Dense link lists where the animation creates too much movement.

#### CSS Implementation

```css
/* Variant A: Left to right expand */
.link-underline {
  position: relative;
  text-decoration: none;
  color: inherit;
}

.link-underline::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 100%;
  height: 2px;
  background: currentColor;
  transform: scaleX(0);
  transform-origin: left center;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

.link-underline:hover::after {
  transform: scaleX(1);
}

/* Variant B: Center outward expand */
.link-underline--center::after {
  transform-origin: center center;
}

/* Variant C: Always visible, thickens on hover */
.link-underline--thick::after {
  transform: scaleX(1);
  height: 1px;
  transition: height 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

.link-underline--thick:hover::after {
  height: 3px;
}

/* Variant D: Accent color underline */
.link-underline--accent::after {
  background: var(--color-accent, #2563EB);
  height: 3px;
  bottom: -4px;
}

@media (prefers-reduced-motion: reduce) {
  .link-underline::after {
    transition: none;
    transform: scaleX(1);
  }
}
```

#### Framer Motion Implementation

```tsx
import { motion } from 'framer-motion';

interface AnimatedLinkProps {
  href: string;
  children: React.ReactNode;
  className?: string;
}

function AnimatedLink({ href, children, className }: AnimatedLinkProps) {
  return (
    <motion.a
      href={href}
      className={className}
      style={{ position: 'relative', textDecoration: 'none' }}
      initial="rest"
      whileHover="hover"
      animate="rest"
    >
      {children}
      <motion.span
        style={{
          position: 'absolute',
          bottom: -2,
          left: 0,
          width: '100%',
          height: 2,
          background: 'currentColor',
          originX: 0,
        }}
        variants={{
          rest: { scaleX: 0 },
          hover: { scaleX: 1 },
        }}
        transition={{ duration: 0.3, ease: [0.16, 1, 0.3, 1] }}
      />
    </motion.a>
  );
}

export default AnimatedLink;
```

---

### M11 -- Image Zoom Reveal

**Category:** Hover/Reveal
**When to use:** Image galleries, card grids with thumbnails, portfolio project previews.
**When NOT to use:** Images that are already at full resolution. Decorative images where interaction adds no value.

#### CSS Implementation

```css
.image-zoom {
  overflow: hidden;
  border-radius: inherit;
}

.image-zoom img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform: scale(1.05);
  transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}

.image-zoom:hover img {
  transform: scale(1.12);
}

/* With overlay text reveal */
.image-zoom__overlay {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: flex-end;
  padding: 24px;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.6) 0%, transparent 50%);
  opacity: 0;
  transition: opacity 0.4s ease;
}

.image-zoom:hover .image-zoom__overlay {
  opacity: 1;
}

.image-zoom__overlay-text {
  color: #fff;
  transform: translateY(20px);
  transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.image-zoom:hover .image-zoom__overlay-text {
  transform: translateY(0);
}

@media (prefers-reduced-motion: reduce) {
  .image-zoom img {
    transform: none;
    transition: none;
  }
  .image-zoom__overlay {
    opacity: 1;
    transition: none;
  }
  .image-zoom__overlay-text {
    transform: none;
    transition: none;
  }
}
```

#### Framer Motion Implementation

```tsx
import { motion } from 'framer-motion';

interface ImageZoomCardProps {
  src: string;
  alt: string;
  title?: string;
  subtitle?: string;
}

function ImageZoomCard({ src, alt, title, subtitle }: ImageZoomCardProps) {
  return (
    <motion.div
      style={{ position: 'relative', overflow: 'hidden', borderRadius: 8 }}
      initial="rest"
      whileHover="hover"
      animate="rest"
    >
      <motion.img
        src={src}
        alt={alt}
        style={{ width: '100%', height: '100%', objectFit: 'cover' }}
        variants={{
          rest: { scale: 1.05 },
          hover: { scale: 1.12 },
        }}
        transition={{ duration: 0.6, ease: [0.16, 1, 0.3, 1] }}
      />

      {title && (
        <motion.div
          style={{
            position: 'absolute',
            inset: 0,
            display: 'flex',
            flexDirection: 'column',
            justifyContent: 'flex-end',
            padding: 24,
            background: 'linear-gradient(to top, rgba(0,0,0,0.6) 0%, transparent 50%)',
          }}
          variants={{
            rest: { opacity: 0 },
            hover: { opacity: 1 },
          }}
          transition={{ duration: 0.3 }}
        >
          <motion.h3
            style={{ color: '#fff', margin: 0 }}
            variants={{
              rest: { y: 20, opacity: 0 },
              hover: { y: 0, opacity: 1 },
            }}
            transition={{ duration: 0.4, ease: [0.16, 1, 0.3, 1] }}
          >
            {title}
          </motion.h3>
          {subtitle && (
            <motion.p
              style={{ color: 'rgba(255,255,255,0.8)', margin: '4px 0 0' }}
              variants={{
                rest: { y: 20, opacity: 0 },
                hover: { y: 0, opacity: 1 },
              }}
              transition={{ duration: 0.4, ease: [0.16, 1, 0.3, 1], delay: 0.05 }}
            >
              {subtitle}
            </motion.p>
          )}
        </motion.div>
      )}
    </motion.div>
  );
}

export default ImageZoomCard;
```

---

## PAGE TRANSITION

### M12 -- Cross-Fade Page Transition

**Category:** Page Transition
**When to use:** Multi-page apps, portfolio sites navigating between projects, any page-to-page transition where visual continuity matters.
**When NOT to use:** Pages that must load instantly (e-commerce checkout, forms). Apps where users navigate rapidly between many pages.

#### CSS Implementation (View Transitions API)

```css
/* Modern: View Transitions API (Chrome 111+) */
@view-transition {
  navigation: auto;
}

::view-transition-old(root) {
  animation: fadeOut 0.3s cubic-bezier(0.76, 0, 0.24, 1);
}

::view-transition-new(root) {
  animation: fadeIn 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

@keyframes fadeOut {
  from { opacity: 1; transform: scale(1); }
  to   { opacity: 0; transform: scale(1.04); }
}

@keyframes fadeIn {
  from { opacity: 0; transform: scale(0.96); }
  to   { opacity: 1; transform: scale(1); }
}

@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(root),
  ::view-transition-new(root) {
    animation-duration: 0.01s;
  }
}
```

#### Framer Motion Implementation (with AnimatePresence)

```tsx
import { motion, AnimatePresence } from 'framer-motion';
import { useLocation } from 'react-router-dom'; // or next/router

const pageVariants = {
  initial: { opacity: 0, scale: 0.96 },
  animate: {
    opacity: 1,
    scale: 1,
    transition: {
      duration: 0.4,
      ease: [0.16, 1, 0.3, 1],
    },
  },
  exit: {
    opacity: 0,
    scale: 1.04,
    transition: {
      duration: 0.3,
      ease: [0.76, 0, 0.24, 1],
    },
  },
};

interface PageTransitionProps {
  children: React.ReactNode;
}

function PageTransition({ children }: PageTransitionProps) {
  const location = useLocation();

  return (
    <AnimatePresence mode="wait">
      <motion.div
        key={location.pathname}
        variants={pageVariants}
        initial="initial"
        animate="animate"
        exit="exit"
      >
        {children}
      </motion.div>
    </AnimatePresence>
  );
}

export default PageTransition;
```

**Next.js App Router usage:**
```tsx
// app/template.tsx
'use client';

import { motion } from 'framer-motion';

export default function Template({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease: [0.16, 1, 0.3, 1] }}
    >
      {children}
    </motion.div>
  );
}
```

---

### M13 -- Slide with Spring Physics

**Category:** Page Transition
**When to use:** Mobile-feel web apps, onboarding wizards, tab-based interfaces, slide-based layouts.
**When NOT to use:** Content-heavy pages where the slide feels gimmicky. Desktop-first apps where users expect instant page loads.

#### CSS Implementation

```css
/* CSS spring approximation using cubic-bezier */
.slide-page {
  position: absolute;
  inset: 0;
  will-change: transform;
}

.slide-page--enter {
  animation: slideIn 0.5s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
}

.slide-page--exit {
  animation: slideOut 0.4s cubic-bezier(0.76, 0, 0.24, 1) forwards;
}

/* Forward navigation (left slide) */
@keyframes slideIn {
  from { transform: translateX(100%); }
  to   { transform: translateX(0); }
}

@keyframes slideOut {
  from { transform: translateX(0); }
  to   { transform: translateX(-30%); opacity: 0.5; }
}

/* Back navigation (right slide) */
@keyframes slideInReverse {
  from { transform: translateX(-30%); opacity: 0.5; }
  to   { transform: translateX(0); opacity: 1; }
}

@keyframes slideOutReverse {
  from { transform: translateX(0); }
  to   { transform: translateX(100%); }
}

@media (prefers-reduced-motion: reduce) {
  .slide-page--enter,
  .slide-page--exit {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

#### Framer Motion Implementation

```tsx
import { motion, AnimatePresence } from 'framer-motion';
import { useState } from 'react';

type Direction = 'forward' | 'back';

const slideVariants = {
  enter: (direction: Direction) => ({
    x: direction === 'forward' ? '100%' : '-30%',
    opacity: direction === 'forward' ? 1 : 0.5,
  }),
  center: {
    x: 0,
    opacity: 1,
  },
  exit: (direction: Direction) => ({
    x: direction === 'forward' ? '-30%' : '100%',
    opacity: direction === 'forward' ? 0.5 : 1,
  }),
};

const springTransition = {
  type: 'spring' as const,
  stiffness: 300,
  damping: 30,
  mass: 0.8,
};

interface SlidePageProps {
  pageKey: string;
  direction: Direction;
  children: React.ReactNode;
}

function SlideTransition({ pageKey, direction, children }: SlidePageProps) {
  return (
    <div style={{ position: 'relative', overflow: 'hidden', width: '100%', height: '100%' }}>
      <AnimatePresence mode="popLayout" custom={direction}>
        <motion.div
          key={pageKey}
          custom={direction}
          variants={slideVariants}
          initial="enter"
          animate="center"
          exit="exit"
          transition={springTransition}
          style={{ position: 'absolute', inset: 0 }}
        >
          {children}
        </motion.div>
      </AnimatePresence>
    </div>
  );
}

export default SlideTransition;
```

**Usage example with step navigation:**
```tsx
function Wizard() {
  const [step, setStep] = useState(0);
  const [direction, setDirection] = useState<Direction>('forward');

  const next = () => { setDirection('forward'); setStep((s) => s + 1); };
  const back = () => { setDirection('back'); setStep((s) => s - 1); };

  return (
    <>
      <SlideTransition pageKey={`step-${step}`} direction={direction}>
        {step === 0 && <StepOne />}
        {step === 1 && <StepTwo />}
        {step === 2 && <StepThree />}
      </SlideTransition>
      <nav>
        <button onClick={back} disabled={step === 0}>Back</button>
        <button onClick={next} disabled={step === 2}>Next</button>
      </nav>
    </>
  );
}
```

---

## Motion Guidelines

### Performance Rules

1. **Only animate `transform` and `opacity`.** These are GPU-composited. Animating `width`, `height`, `margin`, `padding`, `top`, `left` causes layout reflow and jank.
2. **Use `will-change` sparingly.** Only on elements that are actively animating. Remove it after animation completes. Overuse consumes GPU memory.
3. **Cap simultaneous animations at 10-12 elements.** Staggered grids with 30+ items animating at once will drop frames on mid-range devices.

### Accessibility Rules

1. **Always include `prefers-reduced-motion` overrides.** Every CSS animation in this file has one. No exceptions.
2. **Motion should not be the only way to convey information.** If an animation reveals content, the content must be accessible without the animation.
3. **Avoid flashing/strobing.** No animation should flash more than 3 times per second (WCAG 2.3.1).

### Duration Guidelines

| Motion Type | Duration Range | Why |
|-------------|---------------|-----|
| Micro-interaction (button, toggle) | 100-200ms | Must feel instant |
| Element entrance | 300-600ms | Perceptible but not slow |
| Page transition | 300-500ms | Must not block navigation flow |
| Background/ambient | 10-30s+ | Barely perceptible movement |
| Scroll-linked | Driven by scroll | No fixed duration, tied to user input |

### Easing Selection

| Easing | When to Use |
|--------|-------------|
| `cubic-bezier(0.16, 1, 0.3, 1)` (expo-out) | Default for most entrances and reveals |
| `cubic-bezier(0.76, 0, 0.24, 1)` (expo-in-out) | Page transitions, symmetrical animations |
| `cubic-bezier(0.34, 1.56, 0.64, 1)` (back-out) | Playful entrances, bouncy UI elements |
| `linear` | Scroll-driven animations only |
| `ease` | Almost never -- too generic, signals no design intent |
