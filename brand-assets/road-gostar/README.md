# ROAD GOSTAR — Brand Asset System

**هویت بصری رسمی شرکت راد گستر**  
**English name:** ROAD GOSTAR  
**Selected direction:** B — Architectural Infrastructure

This folder is the canonical, self-contained brand asset library. Existing website files in the repository root are not modified by the brand asset build.

## Use the correct lockup for each placement

| Application | Recommended artwork |
|---|---|
| Formal letterheads, contracts, tenders, proposals | `generated/logos/svg/road-gostar-primary-horizontal.svg` |
| Narrow portrait signage, cover pages | `generated/logos/svg/road-gostar-stacked.svg` |
| Website masthead | `generated/logos/svg/road-gostar-website-header.svg` |
| Footer / narrow document bands | `generated/logos/svg/road-gostar-wordmark.svg` |
| Browser tab | `generated/digital/favicon.svg` or `.ico` |
| Social profile / app tile | `generated/logos/svg/road-gostar-social-avatar.svg` |
| Compact UI / watermark | `generated/logos/svg/road-gostar-symbol-simplified.svg` |
| Official stamp | `generated/logos/svg/road-gostar-seal.svg` |
| One-colour laser, engraving, embroidery | `generated/logos/svg/road-gostar-monochrome-navy.svg` or `uniform-embroidery.svg` |
| Vehicle livery and fleet graphics | `generated/logos/svg/road-gostar-vehicle-livery.svg` |
| Dark vehicle panels / dark walls | `generated/logos/svg/road-gostar-vehicle-livery-reversed.svg` |
| Construction-site hoarding / perimeter board | `generated/logos/svg/road-gostar-site-hoarding.svg` |
| Hard hats and small safety equipment | `generated/logos/svg/road-gostar-helmet-mark.svg` |
| Presentation and tender cover | `generated/logos/svg/road-gostar-presentation-cover.svg` |

## Deliverable formats
- **SVG:** primary vector masters; scale indefinitely without raster pixelation.
- **PDF:** vector print masters and a five-page visual identity guide.
- **EPS:** vector exchange format for print and fabrication suppliers.
- **PNG:** transparent raster exports in multiple sizes, up to 4096 px for key marks.
- **WebP:** lossless web assets.
- **ICO:** multi-size favicon package.
- **Editable SVG sources:** live-text artwork in `generated/source/`.
- **Production SVG/PDF/EPS:** text converted to outlines/paths; no font substitution at print time.
- **Builder source:** `tools/build_assets.py.gz.b64` is a gzip-compressed, Base64-encoded Python source; decoded and run by the included workflow.

## Official palette
- Architectural Navy — `#182B3A`
- Bronze Gold — `#B68A45`
- Steel Blue — `#344B5C`
- Structural Silver — `#D6D9D8`
- Warm Ivory — `#F4F2EC`
- Industrial Black — `#101820`

Machine-readable JSON and CSS tokens are inside `generated/colors/`.

## Quality and fabrication notes
SVG, EPS and vector PDF masters do not pixelate when zoomed because they contain vector geometry. PNG is raster and is supplied at high pixel dimensions, but it is not an infinitely scalable master. Use SVG/PDF/EPS for large signs, CNC/laser and print-vendor handoff. For colour-critical print, the supplier must convert the RGB palette to the actual print process and approve a physical proof. Use the single-colour seal for stamps and verify minimum line gaps with the stamp maker.

**No logo stretching, skewing, arbitrary recolouring, shadows, bevel effects, or typography substitutions.** Do not use a detailed full lockup at favicon or embroidery scale; use the application-specific simplified artwork instead.

Trademark search/registration clearance is not included in this design delivery.
