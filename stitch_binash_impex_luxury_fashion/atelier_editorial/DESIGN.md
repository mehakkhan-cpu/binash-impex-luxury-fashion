---
name: Atelier Editorial
colors:
  surface: '#fbf9f5'
  surface-dim: '#dbdad6'
  surface-bright: '#fbf9f5'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f3ef'
  surface-container: '#efeeea'
  surface-container-high: '#eae8e4'
  surface-container-highest: '#e4e2de'
  on-surface: '#1b1c1a'
  on-surface-variant: '#444748'
  inverse-surface: '#30312e'
  inverse-on-surface: '#f2f0ed'
  outline: '#747878'
  outline-variant: '#c4c7c7'
  surface-tint: '#5f5e5e'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#1c1b1b'
  on-primary-container: '#858383'
  inverse-primary: '#c9c6c5'
  secondary: '#725b38'
  on-secondary: '#ffffff'
  secondary-container: '#fedeb2'
  on-secondary-container: '#78603e'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#1d1b18'
  on-tertiary-container: '#87837f'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e5e2e1'
  primary-fixed-dim: '#c9c6c5'
  on-primary-fixed: '#1c1b1b'
  on-primary-fixed-variant: '#474646'
  secondary-fixed: '#fedeb2'
  secondary-fixed-dim: '#e0c298'
  on-secondary-fixed: '#281800'
  on-secondary-fixed-variant: '#584323'
  tertiary-fixed: '#e7e1dc'
  tertiary-fixed-dim: '#cbc5c1'
  on-tertiary-fixed: '#1d1b18'
  on-tertiary-fixed-variant: '#494643'
  background: '#fbf9f5'
  on-background: '#1b1c1a'
  surface-variant: '#e4e2de'
typography:
  display-hero:
    fontFamily: Playfair Display
    fontSize: 72px
    fontWeight: '400'
    lineHeight: 80px
    letterSpacing: -0.02em
  display-hero-mobile:
    fontFamily: Playfair Display
    fontSize: 44px
    fontWeight: '400'
    lineHeight: 52px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Playfair Display
    fontSize: 48px
    fontWeight: '400'
    lineHeight: 56px
    letterSpacing: -0.015em
  headline-lg-mobile:
    fontFamily: Playfair Display
    fontSize: 34px
    fontWeight: '400'
    lineHeight: 42px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Playfair Display
    fontSize: 32px
    fontWeight: '500'
    lineHeight: 40px
    letterSpacing: 0em
  headline-sm:
    fontFamily: Playfair Display
    fontSize: 24px
    fontWeight: '500'
    lineHeight: 32px
    letterSpacing: 0em
  title-editorial:
    fontFamily: Playfair Display
    fontSize: 20px
    fontWeight: '400'
    lineHeight: 28px
    letterSpacing: 0.02em
  body-lg:
    fontFamily: Hanken Grotesk
    fontSize: 17px
    fontWeight: '300'
    lineHeight: 28px
    letterSpacing: 0.01em
  body-md:
    fontFamily: Hanken Grotesk
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 24px
    letterSpacing: 0.01em
  body-sm:
    fontFamily: Hanken Grotesk
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
    letterSpacing: 0.02em
  label-caps-lg:
    fontFamily: Hanken Grotesk
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.18em
  label-caps-md:
    fontFamily: Hanken Grotesk
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
    letterSpacing: 0.22em
  label-caps-sm:
    fontFamily: Hanken Grotesk
    fontSize: 9px
    fontWeight: '600'
    lineHeight: 12px
    letterSpacing: 0.26em
spacing:
  gutter: 1.5rem
  gutter-desktop: 2.5rem
  margin: 1.5rem
  margin-tablet: 3rem
  margin-desktop: 5rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 2rem
  space-xl: 4rem
  space-2xl: 6rem
---

## Brand & Style

The design system embodies the disciplined restraint, timeless pedigree, and uncompromising craftsmanship of classic high-fashion houses like Ralph Lauren Purple Label and Loro Piana. Tailored for discerning international clientele, private clients, and editorial connoisseurs, the visual narrative prioritizes silent authority over trend-chasing ornamentation.

The core aesthetic combines **Editorial Minimalism** with **Haute Couture Architecture**:
- **Monolithic Balance:** Generous, intentional negative space that allows garments, silhouettes, and typography to breathe like spreads in an archival exhibition monograph.
- **Architectural Framing:** Razor-thin structural borders (`1px`) defining precision grid cells without heavy drop shadows or rounded pill shapes.
- **Tactile Restraint:** Surfaces evoke matte silk, unlacquered metals, combed vicuña, and hand-milled warm vellum.
- **Micro-Interactions:** Subtle, deliberate transitions (opacity shifts, tracking expansion, hairline underlines) that evoke physical tailoring rather than digital novelty.

## Colors

The palette relies on a tonal, high-contrast interplay between deep obsidian voids and rich vellum undertones, warmed by antiqued champagne gold and weathered stone.

- **Obsidian Core (`#0B0B0B` / `#121212`):** Grounded primary black used for structural display typography, formal buttons, and architectural dividers. Avoid pure `#000000` to maintain natural optical softness.
- **Warm Ivory / Cream Canvas (`#FDFBF7` / `#F5F2EB`):** The primary canvas foundation. It emits an organic, archival book-paper glow that avoids sterile tech whites.
- **Champagne Gold Accents (`#C5A880`):** Muted, brushed, and desaturated. Used strictly for subtle status indicators, active tabs, monogram details, and curated highlights. Never rendered with loud reflective gradients.
- **Warm Taupe & Stone Grey (`#7A7672` / `#E8E4DF`):** Intermediate values for subtle hairlines, secondary metadata, running headers, and inactive states.

In dark contexts (such as VIP salons or evening collection reveals), invert the hierarchy: canvas shifts to `#0B0B0B`, typography to `#FDFBF7`, and hairlines to `#1F1E1D` with `#C5A880` accents.

## Typography

The typographic hierarchy creates a tension between the classical high-contrast strokes of transitional serif display fonts and the architectural precision of an understated sans-serif.

- **Headlines & Editorial Titles:** Rendered in `Playfair Display`. Titles emphasize traditional book proportions, unhurried line-heights, and precise kerning. Never use heavy weights above 500. Italic variants are reserved for bespoke collection subtitles and provenance callouts.
- **Body & Continuous Reading:** Rendered in `Hanken Grotesk` at weights 300 (Light) and 400 (Regular). Crisp geometric construction offers effortless scannability without competing with editorial headings.
- **Labels, Navigation, & Metadata:** Set in uppercase `Hanken Grotesk` with prominent tracking (`0.18em` to `0.26em`). This creates an immediate cataloging feel typical of luxury garment tags and atelier registries.

## Layout & Spacing

The layout is grounded in a classic 12-column architectural grid inspired by European broadsheet fashion journals.

- **Canvas Margins & Gutters:** Desktop experiences utilize expansive outer margins (`margin-desktop: 5rem`) and structural gutters (`gutter-desktop: 2.5rem`). Content does not stretch edge-to-edge; imagery and product presentations anchor to disciplined ratios (e.g., 4:5 portrait for lookbooks, 16:9 for runway cinematic captures).
- **Asymmetric Composition:** Modules alternate purposefully between wide single-column hero narratives, offset dual-column pairings (e.g., text spanning 4 columns pinned next to imagery spanning 7 columns), and rhythmic 4-column product galleries.
- **Vertical Cadence:** Vertical spacing favors generosity (`space-xl` and `space-2xl`) to avoid visual density. Negative space acts as an active design material denoting value, calm, and exclusivity.
- **Breakpoints:**
  - `Desktop` (≥ 1280px): Strict 12-column structure with full margins.
  - `Tablet` (768px – 1279px): 8-column layout, `margin-tablet: 3rem`.
  - `Mobile` (< 768px): 4-column layout, `margin: 1.5rem`. Editorial titles scale using the provided mobile typography tokens while retaining their high-impact line-heights.

## Elevation & Depth

This design system deliberately rejects heavy skeuomorphism, colored glows, and blurred dropshadows. Depth is achieved purely through layered tonal planes and razor-thin linear divisions:

- **1px Luxury Hairlines:** Visual layers are delimited by `1px solid #E8E4DF` (on light surfaces) or `1px solid #1F1E1D` (on dark surfaces). These linear partitions echo fine seam stitching and bespoke stationery borders.
- **Tonal Stepping:** Layering relies on shifts between base canvas `#FDFBF7`, elevated card backdrop `#F5F2EB`, and recessed inset `#ECE7DF`.
- **Editorial Hover & Focus:** Interactive elevations do not lift elements vertically using drop shadows. Instead, interactive states reveal a razor-thin internal border, a subtle crossfade to an alternate garment crop, or a delicate micro-rule sliding beneath labels.
- **Overlays & Modals:** Slide-over atelier drawers and garment detail sheets use a semi-opaque `#0B0B0B` backdrop at `40%` opacity, paired with crisp `1px` inner structural outlines, maintaining absolute architectural clarity.

## Shapes

The design system enforces a zero-radius shape system (`roundedness: 0`). 

- **Pure Orthogonal Geometries:** Every button, image container, form input, divider, tag, and modal drawer terminates in razor-sharp 90-degree corners. 
- **Philosophical Grounding:** Curvature and rounded pill buttons are strictly avoided; rectangular discipline communicates timeless architectural permanence, tailored fabric panels, and the physical silhouette of formal garment boxes and invitations.

## Components

### Buttons
- **Primary:** Solid `#0B0B0B` background with `#FDFBF7` typography (`label-caps-md`). Zero border radius, 0 tracking expansion on hover, and an unhurried `200ms` background transition to `#1F1E1D`.
- **Secondary (Outline):** Pure transparent background framed with a `1px solid #0B0B0B` hairline. Text in `#0B0B0B`. Hover fills the background with `#0B0B0B` and shifts text to `#FDFBF7`.
- **Tertiary (Text Editorial):** Borderless. Uppercase tracking (`label-caps-md`) with an explicit `1px` underline offset by `6px`. Underline transitions smoothly from `#7A7672` to `#C5A880` on focus or hover.

### Chips & Filter Tags
- Rendered as understated geometric rectangles bordered with `1px solid #E8E4DF`.
- Text styled in `label-caps-sm`.
- Active state transitions the border to `#0B0B0B` with an interior fill of `#F5F2EB` and text in `#0B0B0B`. No round tags or close "x" bubbles; active removal uses a minimal hairline glyph (`×`).

### Product & Editorial Cards
- Flat container with no shadow. Enclosed by an optional `1px solid #E8E4DF` partition or separated purely through grid whitespace.
- Imagery utilizes a strict 4:5 aspect ratio with neutral warm grey picture backing (`#F5F2EB`).
- Typography stack beneath image: Category (`label-caps-sm`, `#7A7672`), Garment Title (`title-editorial`, `#0B0B0B`), Price/Edition (`body-sm`, `#0B0B0B`).

### Form Input Fields
- Underlined architectural treatment or flat box variant with `1px solid #E8E4DF`.
- Pure `#FDFBF7` fill. Floating or top-aligned labels set in `label-caps-sm` with `#7A7672`.
- Focus state shifts bottom hairline or complete border to `1px solid #0B0B0B` without outer glow rings. Error states use a subdued ochre-brick tone (`#9E382B`), preserving dignity.

### Checkboxes & Radio Buttons
- Crisp square boxes (`checkbox`) and minimal diamond or square indicators (`radio`) with `1px solid #7A7672`. Zero rounded corners.
- Selected state fills with `#0B0B0B` containing a razor-thin internal mark in `#FDFBF7`.

### Lists & Specifications
- Technical garment data (fabric composition, weave origin, sizing) displays in tabular broadsheet format.
- Rows separated by `1px solid #E8E4DF`.
- Left-aligned labels in `label-caps-sm` (`#7A7672`), right-aligned values in `body-md` (`#0B0B0B`).

### Bespoke House Components
- **Monogram Plaque:** A micro-component for authentication and provenance badges, framed in a double `1px` border with champagne gold (`#C5A880`) micro-lettering.
- **Lookbook Carousel Indicator:** Minimalist horizontal hairline segments acting as progress trackers, shifting from `#E8E4DF` to `#0B0B0B` as sections advance.