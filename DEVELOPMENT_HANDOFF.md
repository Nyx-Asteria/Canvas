# Canvas 2.0.0 development handoff

## 2026-12-03: shared icon artwork handoff (approved design, not implemented)

Canvas Community will process one source glyph into six transparent 99 × 99 PNGs. The centered, aspect-preserving glyph fits within an 84 × 84 box for Kia and a 56 × 56 box for Hyundai Day and Night. Each appearance has a normal and a disabled version for authoring previews or standalone downloads. Render both sizes directly from the original artwork rather than shrinking a generated Kia PNG.

Canvas still consumes only the three normal variants under each app: `Icon.png` (Kia/universal), `IconDay.png` (Hyundai Day), and `IconNight.png` (Hyundai Night). These geometry targets guide authoring only; do not add an inner-size validation rule, resize imported art at runtime, or change the existing variant resolution and OEM fallback behavior. Disabled previews/downloads do not enter the pack ZIP; Canvas continues generating disabled artwork from the selected variant at runtime.

Leave the PNG background transparent. Hyundai launchers that add a plate continue to own it; do not bake one into the pack or draw a second one in Canvas. Hyundai launcher fit, including the 56 px starting target, needs on-device verification. Check normal and disabled states on a plate-drawing Hyundai and a launcher that leaves icons floating; verify missing variants fall back and Native restores stock artwork. No changes to the pack schema, built-in assets, or runtime are included in this docs update.

Community authoring details: [Icon Studio development handoff](https://github.com/Nyx-Asteria/Canvas-Community/blob/main/DEVELOPMENT_HANDOFF.md).

## Shared UI foundation

Ported AppTheme and KiaUi from Comfort 2.0.0 commit 198d5041eb1b3f51c73c619cb61e9c58c3bd1d0b. Only package namespace and explicit forceDark parameter changed; no Comfort dependency. Palette is approximate, not extracted OEM artwork. Namespace is provisional internal Java namespace, not a production package identity decision.

README SVGs are approved visual targets: 29% sidebar, 32-unit header, 38-unit navigation rows, 3 columns by 2 visible gallery rows, fixed Apply footer, selected border and applied checkmark. OEM SystemUI owns status bar. Three independent persistent selections: application theme, icons, wallpaper. USB ZIP data-only imports; no automatic apply. Use real assets for previews; emulator fixtures clearly identified.

Next: build API19 emulator shell using Comfort's aapt2/javac/d8 approach, add CI and tests; inspect legacy package identity and pinned HMG-API before production packaging. Pin Community registry and implement bounded shared ZIP engine after UI foundation. No production hooks or signing changes. No build or vehicle tests run yet. Update this file every commit.
