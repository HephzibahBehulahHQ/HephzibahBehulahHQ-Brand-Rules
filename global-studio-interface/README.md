# Global fixed Studio interface

A Studio is the real native working device/editor. Its landing is a separate educational introduction with actual previews and an Open Studio arrow. Preserve existing routes; Oscilloscope's route is exactly /#studio.

## Layout contract

The Studio fills the viewport using100dvh with a100vh fallback. The page/body does not scroll. Reserve the actual global header/footer heights; let the native workspace occupy minmax(0,1fr). Use min-width:0 and min-height:0 at grid/flex boundaries. Panels may scroll internally. Account and exit controls remain reachable when the workspace is locked.

Keep the product's real tools, measurement displays, component libraries, native menus and properties. A CAD editor follows its drawing contract; an oscilloscope keeps its timebase/voltage/trigger controls; a document editor keeps its document model. Do not replace distinct products with one generic dashboard or invent unsupported hardware behaviour.

Floating controls cannot cover the footer, sample labels, final sidebar menu or critical action. Panel expansion must not shift the canvas. On phones, use the existing responsive drawers/tabs and accessible compact controls. Keep safe-area insets, orientation and on-screen keyboard use in scope. Top/bottom company chrome stays consistent.

## State and release

Leaving/re-entering via hashes/history retains the current mounted native work. Expiry/sign-in must not destroy it. Preserve existing persistence and report real full-reload limits rather than inventing project recovery. Pending operations and global shortcuts obey the actual access gate.

Fingerprint changed CSS, JS and imported dependencies by actual bytes. Warm an old release and navigate to the new HTML; check that old cached code cannot recreate giant logos, visible closed dialogs or mixed-layout failures. Preserve native import/export, examples, units, themes and language.

Acceptance includes a genuine start-to-completion native task, short and wide screens, actual open panels/footer targets, history/draft behaviour, errors and cache-upgrade evidence. A screenshot or responsive CSS alone is not functional acceptance. See the copyable layout.css reference; adopting it still requires product-specific verification.

## Required native workspace controls

Every product Studio provides functional **language, theme, account and search** controls. Keep them reachable on laptop and mobile, including a locked workspace where appropriate. A compact native menu or closeable preferences panel may expose secondary controls; it must open, fit, close and return focus accessibly without hiding the device/editor.

- **Language:** apply supported interface translations and preserve the choice across landing/Studio navigation and reload. Keep original project text, formula identifiers, units and source-reference language intact. State any untranslated specialist content honestly.
- **Theme:** change real interface colours with readable active, disabled and focus states; persist the choice. Keep device signals, plotted measurements, rendered lighting and drawing-paper/project settings independent where those have native engineering meaning. Never filter a lighting simulation merely to imitate a light interface.
- **Account:** open the existing genuine product-specific account/session flow and show its actual state. Preserve the server-authorised trial and mounted work. Do not invent a universal identity, fake sign-in or client-only access gate. A missing backend integration remains an explicit implementation gap.
- **Search:** find meaningful native commands, tools or project content and focus/open actual results. Keep product account permissions and inert/locked-workspace guards in force. Do not expose a decorative search field or claim unsupported capabilities.

Acceptance exercises all four controls on mobile and laptop, including translated-label geometry, preference continuity/reload, genuine account entry, executable search results and retained native work. Public navigation shortcuts must never alter a selected object in the hidden mounted Studio. Record precisely what passed and any owner-authenticated sign-in or backend capability that remains untested.

## Four required interface languages

Every product landing and native Studio must provide English (en), German (de), Yorùbá (yo) and Nigerian Pidgin (pcm). Do not remove Yoruba or Nigerian Pidgin when adding a new landing or a shared header. Keep the existing theme, account and search requirements.

Each selection must change real common interface labels, learning instructions and navigation, remain legible on mobile and laptop, and persist across landing/Studio navigation and reload. Test all four choices; a selector that only changes its own label or the HTML language attribute is incomplete. Keep user-authored project text, engineering identifiers and quoted source editions unchanged. Disclose untranslated specialist material honestly.

Reopen a previous release when any of these four languages is absent or nonfunctional. Documentation updates alone do not install translations in independent products.
