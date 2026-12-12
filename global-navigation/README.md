# Global company navigation

Every product landing page and Studio uses the same corporate identity and destination contract. Product-native tools stay independent and retain their approved layout.

## Header

Place the official HB identity and name beside the five clickable brands, in this order: ⚡ Elektroniker | 📈 Trading | 🤖 AI | ✝️ Evangelist | 🏛️ Politics. Each links to the matching brand on the principal product website. Prefer a single row; collapse labels to accessible icons when space is constrained. Supply visible keyboard focus, a name/tooltip and an adequate touch target. Do not add a duplicate corporate top bar.

Place the real Open Studio arrow at the right on product landings, using the existing native Studio route. Account/avatar/sign-in belongs in the Studio's existing account slot. Theme/language controls must remain reachable without overlap; offer only implemented choices.

## Footer

Use the official company identity, five brands and contact/social destinations from navigation.config.json. Do not repeat private email/location blocks from Admin. Preserve access to every footer link; move or dock floating BOT controls when they cover a real target. Verify expanded menus at the bottom of short screens, not just their closed state.

## Behaviour

Documentation/landing pages may scroll with a visible header. Studios reserve header/footer space in their fixed viewport. Menus overlay rather than resize the native canvas; close on Escape, return focus and stay within the usable height. A computed sticky value alone is not evidence: scroll the actual scrolling ancestor and check the header and footer hit targets.

Clean page routes use a path or a meaningful hash. Keep product files/download extensions where required. Product and brand links must represent actual approved classification, not a guessed mapping. Existing workflows and renderer/component standards in hb-design-system remain applicable.

## Acceptance

Check 320, 390, 1280, 1920 and 2048px widths, short 568px screens, landscape, Chrome and WebKit, keyboard/touch, theme/language states and active dropdowns. Use responsive layouts, never a horizontal document scrollbar. Validate warm old-cache navigation into the new header/style/module graph.
