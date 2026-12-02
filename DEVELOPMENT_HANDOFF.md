# Canvas 2.0.0 development handoff

## Shared UI foundation

Ported AppTheme and KiaUi from Comfort 2.0.0 commit 198d5041eb1b3f51c73c619cb61e9c58c3bd1d0b. Only package namespace and explicit forceDark parameter changed; no Comfort dependency. Palette is approximate, not extracted OEM artwork. Namespace is provisional internal Java namespace, not a production package identity decision.

README SVGs are approved visual targets: 29% sidebar, 32-unit header, 38-unit navigation rows, 3 columns by 2 visible gallery rows, fixed Apply footer, selected border and applied checkmark. OEM SystemUI owns status bar. Three independent persistent selections: application theme, icons, wallpaper. USB ZIP data-only imports; no automatic apply. Use real assets for previews; emulator fixtures clearly identified.

Next: build API19 emulator shell using Comfort's aapt2/javac/d8 approach, add CI and tests; inspect legacy package identity and pinned HMG-API before production packaging. Pin Community registry and implement bounded shared ZIP engine after UI foundation. No production hooks or signing changes. No build or vehicle tests run yet. Update this file every commit.
