# 22 · Multilingual components and accessible interaction
Sources [WCAG] [APG] [TOKENS] [BIDI] [AX].

## Type and tokens
Start with primitive ink-900 → semantic text-primary → component dialog-title. Remap semantics per theme and forced colors. Test actual state pairs after alias resolution. Inventory variants before adding a token. Deprecate aliases with a migration window. Pair fonts by perceived size, weight, fallback metrics and script coverage. Try a heading clamp(1.5rem, 1rem + 2vw, 3rem) and verify zoom, long labels and user text spacing. For variable fonts inspect supported weight and optical size axes, start with font-optical-sizing:auto and check small captions. Allow extra line height for Bangla marks. Compare fallback and loaded wraps.

Set document lang and dir. Use logical spacing, dir=auto for unknown text and bdi for isolated user names. Mirror directional navigation, preserve quantitative meaning and media controls. Test Arabic mixed with IDs and currency, doubling label lengths, plural categories, zero values and timezone boundaries. Format numbers and dates using the intended locale and explicit zone. Preserve machine-readable originals.

## Interaction contracts
- Multi-step form. Announce progress, associate inline errors, focus a linked summary after submit, preserve safe edits across back and timeout. Preview destructive consequences and test double activation.
- Command palette. Give a discoverable button alongside a configurable shortcut. In a modal use a labelled search field, accessible results and result count. Support arrows, Enter, Escape and focus return. Avoid stealing typing or IME composition.
- Data grid. Prefer a native table with captions, header scope, sort buttons and announced order for reading. Use interactive grid semantics only with managed arrow navigation, edit mode, escape and stable focus through virtualization. Announce selection scope including off-page rows. Offer non-drag reordering.
- Chart. State metric, units, time range, source and accessible summary. Show labels and patterns beside color. Provide equivalent data table and keyboard-accessible controls for filters and data details. Distinguish missing from zero. Preserve scale context and expose stale or partial data.
- Reduce cognitive load with predictable navigation, grouped instructions, examples near fields, review and correction, saved progress and adjustable timeouts. For media check captions, transcript, relevant audio description and player keyboard access. For documents verify tags, headings, language, reading order, links and table headers or supply equivalent accessible HTML.

## Manual matrix
Record OS, device, browser, AT and versions, expected utterance meaning, observed task, criterion, evidence and retest. Use audience-supported combinations. On Windows with NVDA plus Firefox or Chrome navigate headings, forms and status changes, then repeat with contrast themes. On Safari and VoiceOver check rotor and touch order on iOS. On Android Chrome and TalkBack swipe, activate and recover with soft keyboard open. Include actual narrow hardware, landscape, zoom and slow input. Verify focus restoration on close, async errors, virtualized rows and keyboard-only alternatives. Automation in 18 supplements these checks. Mark unavailable combinations NOT RUN.

Identify the actual drag task before choosing an alternative. For example, reordering needs move controls and a range needs endpoints. Compare chart and table after equivalent keyboard, touch and pointer actions. Verify retained focus and announced status.
