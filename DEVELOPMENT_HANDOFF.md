# Development handoff

## Checkpoint: clean rewrite foundation

Branch: 2.0.0. Legacy implementation preserved on main and in Git history. This checkpoint intentionally contains documentation only; no inherited implementation, build workflows or assets.

Confirmed design: Canvas; Comfort KiaUI/AppTheme; Kia default, Hyundai Light and Hyundai Dark; fixed sidebar; three-column vertically scrolling galleries; six complete pack cards visible; six icons per preview; nine test packs and twelve test wallpapers; native option; built-in Kia/Hyundai custom packs; USB imports; wallpaper management; reviewed signed community distribution.

Next: inspect Comfort's actual portable components and legacy Canvas implementation before choosing build configuration or copying assets. Verify exact icon/background dimensions from legacy source rather than guessing. Preserve package compatibility and investigate migration separately.

No build or vehicle tests run: no executable implementation exists at this checkpoint. Update this file in every development commit.

README now includes two vector-drawn concept previews under docs/previews. These are documentation assets only, recreated from the agreed gallery layouts, not emulator screenshots. Canvas Community is a proposed separate GitHub Pages project; no repository or website created yet.
