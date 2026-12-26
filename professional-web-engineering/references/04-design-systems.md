# 04 · Turn art direction into a contract
Sources [ATOMIC] [UI] [TOKENS] [GOV] [WCAG]. Examples are starting points.

## Establish just enough structure
1. Inventory existing CSS variables, utilities, component variants and visual exceptions. Map raw values to semantic roles, then components. Example: palette.ink700 → text.primary → field.label. Keep theme-specific assignments in one layer. Use project-native tokens, optionally exchange them with DTCG format. Do not add a token pipeline for a small site without a reason.
2. Record background, foreground, surface, border, link, action, focus, success, warning and error pairs in each supported theme. Test actual composited colors over hover, pressed, selected and media backgrounds. Distinguish state with shape, label or icon as well as hue. If brand yellow fails on white, retain it as an accent or pair it with a tested dark label. Do not silently change the brand.
3. Set display, heading, body, label, numeric and caption roles. Record family, script fallback, weight, fluid min/max, leading, tracking and line measure. Try 1rem body and about 60–75 Latin characters for long reading, then check actual glyphs. Use rem-based bounds and test zoom. Avoid tracking and tight line boxes that damage Bangla conjuncts or vowel signs. Match fallback metrics to reduce jumps.
4. Establish content and reading widths separately. Set gutters, columns, intergroup and intragroup spacing from the content. A trial scale of 4/8/12/16/24/32/48 CSS px is adjustable. Keep related items closer together than adjacent groups. Prefer intrinsic heights, logical properties and consistent control baselines. Align icons optically. Reserve pills for shapes that serve the product. Use depth to distinguish layers.
5. Define component contracts in the existing library where possible. Compose simple controls into task groups, test groups against realistic pages, then adjust the primitives. Avoid abstractions that require unrelated boolean flags or force an identical page structure.

## Describe behavior as well as appearance
| Component | Define and test |
|---|---|
| Action | link vs button, emphasis, intent, size, icon name, focus, hover, pressed, progress, unavailable reason, success and retry |
| Field | visible label, required/optional, description, focus, filled, invalid, read-only, disabled and autofill |
| Navigation | current, collapsed, expanded, keyboard path, focus return and back |
| Card or list | target area, nested action separation, missing media and long titles |
| Dialog | labelled title, entry, escape, inert background and return focus |
| Table | headers, sort state, paging, loading, empty and row actions |

Test a representative component in the densest page, narrowest view, long translation and each supported theme. For a shared change, list consumers, update the source token or variant once, inspect affected pages and record the reason. Never rewrite a baseline to make an unexplained diff pass.

For shared tokens trace alias → semantic role → component in each theme. Reject cycles or missing fallbacks. When renaming, publish a replacement, retain a temporary alias until consumers migrate, document removal timing and compare dense, high contrast, text-spaced and fallback-font states before retiring it.
