# Global canvas, symbols and component behaviour

This is the shared canvas contract for applicable Hephzibah Behulah CAD, schematic and visual-editor products. It consolidates the owner's supplied canvas prompts; the original six files remain alongside this guide and in the immutable source snapshots. Instrument axes, physical dimensions and verified manufacturer definitions retain their product-specific meaning.

## Viewport and working area

- Lock the Studio viewport at 100vw by 100dvh (100vh fallback); no document/body scrolling. Reserve the actual global header and footer, then maximise the remaining native workarea.
- In compact canvas mode, target at least 90% unobstructed drawing area. Use a floating HUD with pointer-events:none on containers and pointer-events:auto on controls.
- Keep telemetry compact, utilities at the upper edge, the component palette at the bottom centre (maximum 76px), and primary run/reset controls at the lower edge. Use accessible internal scrolling/drawers on short screens.
- Double-click opens a small contextual inspector for real instance properties. Menus and popovers must stay inside the usable viewport without obscuring essential controls.

## 100% scale and readable components

- Default logical zoom is 1.0x (100%). New components appear at full ergonomic model scale, not library-thumbnail scale. Do not auto-fit new parts into unreadable miniatures.
- Generic two-terminal schematic parts normally use 96–120 logical-pixel terminal span; multi-pin schematic parts normally use 20–24 units of pin spacing. Library previews scale independently from placed instances.
- Keep model coordinates separate from CSS pixels, backing-store/device-pixel ratio and physical print units. A physical footprint must keep its verified dimensions; a waveform keeps its real time/voltage divisions.
- Preserve existing saved geometry. A scale migration must be explicit, reversible and verified against terminal identities, wires, dimensions and exports. Browser zoom must not redefine model units.

## Navigation, selection and editing

Use cursor-anchored wheel zoom; middle-drag or Space+left-drag pan; explicit Fit(F); a 20-unit major/10-unit minor engineering grid with 20-unit default snapping where appropriate. Support box selection, multi-selection, R90-degree rotation, X/Y mirroring, copy/paste, duplication, Delete/Backspace and command-based Undo/Redo. Never intercept typing inside inputs or break the device's existing documented controls.

## Pins and wires

Provide a 14-CSS-pixel terminal hit radius and 8–10px hover/snap ring. Route orthogonal L/Z wires, allow elbow toggling and finish at the destination terminal. Connections follow stable terminal IDs through movement/rotation. A wire ending on an existing segment creates a junction and merges the actual net; crossings without a junction remain separate. Rubber-banding preserves connectivity and orthogonality.

## Engineering truth and acceptance

A styled line is not electrical connectivity. Deletion, Undo/Redo, save/reopen, import/export, instance edits and component replacement must preserve the real document model. Keep verified definitions immutable; edit instances independently. Distinguish educational models, verified data and hardware-tested behaviour.

Verify large and small screens, pointer/touch/keyboard interaction, actual terminal connections, 100% startup readability, selection, drag/rotate, history and saved-document roundtrips. This document does not assert that every current product already implements every requirement.

## Preserved source inputs

- [Wide canvas and big components](wide%20canvas%20and%20big%20components%20rules.md)
- [Canvas sheet](elect%20canvas%20sheet%20prompt.md.md)
- [Mouse and canvas features](mouse%20click%20and%20canvas%20feature.md)
- [Component connections](how%20component%20should%20connect.md)
- [BOT copilot](adigun%20bot%20copilot.md)
- [Cleanup guidance](cleanup%20prompt.md)
