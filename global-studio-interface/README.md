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
