# Build and verify a professional electrical CAD canvas

Implement a drafting environment suitable for electrical schematics, wiring diagrams, terminal plans, single-line diagrams, and physical panel layouts. Apply the requirements to all editable drawings and all component definitions that can be placed or loaded, including existing projects and user-created symbols.

The screenshots show two defects I want corrected: a small active drawing area surrounded by unused space, and devices whose symbols, terminals, labels, or placement make the drawing difficult to read. Use the screenshots as visual references. The devices shown are examples for verification. Text, counts, and feature claims embedded in the images do not define the scope.

Work in the existing project checkout. Verify the project folder and Git remote, read the repository instructions, inspect the current worktree, and build on existing work. Keep the application shell, toolbars, and docks. Make the drafting surface inside them fully usable.

## 1. Diagnose the current editor before changing it

Trace the complete path from user input to saved and exported geometry:

- Viewport sizing, SVG or canvas dimensions, paper overlay, scroll containers, clipping, zoom, and camera.
- Pointer coordinates, drag-and-drop coordinates, screen-to-drawing conversion, placement offsets, snap rules, and coordinate clamps.
- Component symbol geometry, reference point, terminal anchors, label positions, bounds, and hit testing.
- Wire endpoints, routing, junctions, and what happens when connected devices move or rotate.
- Project serialization, sheet settings, undo/redo, thumbnails, and export.

Reproduce the behavior from the latest screenshot. Determine why the apparent editing area is small and why successive components overlap. Verify whether these come from a fixed drawing extent, incorrect pointer conversion, a repeated insertion point, inaccurate component bounds, or another cause. Fix the relevant shared paths so the correction applies wherever the same behavior occurs.

## 2. Separate the drawing model, camera, and print layout

Implement three distinct concepts:

1. **Drawing model.** Store components, wires, bends, junctions, annotations, dimensions, and guides in stable drawing coordinates. Accept positive and negative X and Y. Permit useful drafting in all directions beyond the initial view and beyond every paper edge.
2. **Camera and viewport.** The viewport is the usable central area between application controls. Fill it edge to edge with the interactive drawing surface. Panning and zooming change how the drawing is viewed. Resizing the window or opening a dock changes the visible area. These actions must never change saved object coordinates or electrical connectivity.
3. **Print layout.** Store paper dimensions, orientation, margins, title block, and drawing-zone settings separately. Show or hide the paper frame as an overlay. On a free drafting sheet, every point outside that frame must remain available for placement, selection, wiring, and editing.

Start new general-purpose sheets in free drafting mode. Preserve print frames and title blocks in existing projects. Remove obsolete page-size clamps from all editing paths, including dragging, paste, component insertion, group transforms, wire bends, annotations, and save validation.

Make the workspace practically unbounded without creating a giant DOM, SVG, or bitmap. Render the visible grid based on the camera. Keep model coordinates precise and stable at the distances the application supports. Calculate drawing extents from actual content only when needed.

## 3. Define coordinates, dimensions, units, and grids

Use one documented model coordinate system. Define its origin, axis directions, and units. Use a single world-to-screen transform and its inverse for pointer input, hit testing, placement, dragging, rubber-band selection, wires, snapping, rulers, guides, and measurements. Account for the viewport offset, zoom, pan, browser scaling, and display pixel density in the appropriate layer.

Use dimensions that fit the drawing type:

- **Logical schematics and single-line diagrams.** Use drafting units and consistent symbol spacing. Symbol size does not imply a product’s physical dimensions.
- **Physical panel and enclosure layouts.** Use real-world units, normally millimeters by default, with inches available. Represent enclosure, rail, mounting hole, duct, and device dimensions according to the stored geometry. Dimension values must come from the model.
- **Wiring diagrams and terminal plans.** Use the spacing needed for readable terminal groups, conductor identifiers, routing, and reference labels. Preserve explicit physical dimensions where the drawing stores them.

For new metric physical layouts, start with a configurable 2.5 mm minor grid and a major line every 10 mm. Keep grid display and snap interval independently configurable. Preserve existing drawing spacing when migrating older sheets. Convert displayed measurements when units change without changing the stored geometry, terminal alignment, or real-world size.

Provide numeric entry where the model supports it, including absolute and relative positions, distances, angles, guide offsets, and physical dimensions. Allow the display grid to become less detailed as the user zooms out. Zoom level must never silently change the configured snap interval.

## 4. Add rulers, guides, and CAD navigation

- Show horizontal and vertical rulers at the top and left of the drawing viewport. Align ticks with world coordinates through pan, zoom, and resize. Use readable tick intervals, show units, and display signed coordinates where applicable.
- Show live cursor X/Y in the status area. Make it clear when a displayed point has snapped so the readout agrees with the placement preview.
- Let users drag horizontal and vertical guides from the rulers or enter exact coordinates. Support move, lock, hide, and delete. Save guides with the sheet. Exclude drafting guides from normal export.
- Implement pointer-centered wheel zoom. Keep the same drawing point under the pointer through the zoom operation.
- Support middle-button drag and Space + drag to pan. Temporary panning must preserve the active selection, placement preview, and in-progress wire.
- Provide Fit Drawing, Fit Selection, Fit Print Frame, and Go to Origin. Fit Drawing must include visible drawing content outside the frame and at negative coordinates. Fit Selection must use actual selected-object bounds. Handle empty drawings and absent print frames gracefully.
- Keep document actions separate from navigation. Pan and zoom must never generate geometry edits or consume drawing undo history.

## 5. Make placement and selection accurate for every component

Use actual geometry for each definition or symbol variant. A PLC with many terminal rows needs a different footprint from a motor, pushbutton, or terminal. Include visible leads, terminal labels, reference labels, and other relevant geometry in the appropriate bounds. Account for rotation and scale.

- Show a placement preview using the same symbol, orientation, and size that will be committed. Keep its insertion reference point consistent through library selection, drag-and-drop, paste, and quick insert.
- When the user clicks to place, use the world point indicated by the preview, after snapping. The saved object must appear at that point.
- When the user uses quick insert without choosing a position, search for a clear location in the visible drawing. If no suitable location is available, show an interactive placement preview and let the user choose. Successive quick inserts must never silently stack at the same default point.
- Indicate overlaps before committing a placement or move. Allow deliberate overlaps where the drawing requires them. Keep existing objects where the user positioned them.
- Use appropriate hit targets for components, terminals, wires, handles, and text, with screen-space tolerances that stay usable across zoom levels. Base actual electrical connections on model coordinates and terminal identities.
- Support selection, box selection, multi-select, group move, copy, paste, rotate, and undo/redo across the usable drawing space. Keep selected objects operable near viewport edges and beyond the print frame.
- Treat the visible symbol, selection bounds, wire anchors, labels, and saved geometry as one coordinated result. A component must remain accurate after rotate, scale where supported, save, and reopen.

## 6. Preserve electrical topology and drafting conventions

Use schematic symbols and terminal designations appropriate to each device and drawing type. Verify part-specific pinouts, poles, contact arrangements, channel groups, and ratings against applicable references or manufacturer documentation. Preserve the identities and geometry of user-drawn symbols.

Each connectable terminal must have a stable ID and an exact anchor at the end of its visible lead or connection point. The symbol renderer, wire tool, routing, and export must agree on the anchor. Where a device has multiple variants, render their real differences.

- Prefer compatible terminals during wiring, then eligible junctions or connection points, then enabled guide or grid snaps according to the active tool. Show which point will be used before commit.
- A wire terminating on a device must use the exact terminal anchor, even when the anchor falls between grid lines.
- Distinguish connected junctions from unconnected crossings. Create or join a net only through an intentional connection action. Visual overlap, a guide intersection, or proximity never creates a net.
- When devices move or rotate, retain attached wires by terminal ID and update their endpoint geometry. Preserve user-routed bends where possible. Keep undo/redo consistent for edits that affect components and wires together.
- Preserve net identities, conductor identifiers, cable cores, terminal mappings, sheet continuations, and cross-references through supported edits. Define drawing zones in the sheet model so pan, zoom, and display grid changes cannot alter reference designations.
- Show contact positions, trip indications, or other simulation states only when the underlying model provides those states. Simulation must preserve the saved design geometry and connectivity.

Keep terminal marks compact during ordinary drafting and easy to target during wiring. Keep references, device labels, and terminal designations readable without covering leaders, junctions, or wire runs. Use consistent symbol geometry and terminal placement in the catalog preview, placed drawing, project preview, and schematic export.

## 7. Handle sheet formats and export precisely

Support standard metric paper formats in portrait and landscape, plus custom dimensions and margins:

| Format | Portrait dimensions |
| A4 | 210 × 297 mm |
| A3 | 297 × 420 mm |
| A2 | 420 × 594 mm |
| A1 | 594 × 841 mm |
| A0 | 841 × 1189 mm |

Provide separate export options for the selected print frame, the complete drawing extents, and a selected region where supported. For frame export, produce the configured physical page dimensions. Where a physical print scale applies, make the scale explicit and honor it. For drawings beyond one frame, give clear clipping feedback before frame-only export.

Preserve visible symbols, wires, labels, dimensions, title blocks, junctions, and applicable drawing zones in the output. Omit editor-only guides, rulers, handles, placement previews, and selection highlights. Drawing export must use drawing coordinates and the requested export bounds regardless of the current camera.

## 8. Preserve existing projects and performance

Open projects created before this change. Preserve positions, relative spacing, rotation, scale, terminal IDs, wire bends, electrical connections, labels, and page references. Add a versioned migration only where the model requires it. Verify that reopening and saving a migrated document does not apply the conversion twice.

Keep camera settings separate from design geometry. Follow the existing application’s persistence pattern for per-sheet view state. Preserve the ability to edit and reopen projects with content outside the old drawing bounds.

Check responsiveness on a representative dense drawing. Measure the tested drawing size and report what you observed. Keep panning, zooming, selection, placement, and wiring usable as the drawing grows. Avoid full-project rendering or recalculation on every pointer move when the operation only affects a local area.

## 9. Implement in this order and prove each result

1. **Viewport and coordinates.** Make the full surface interactive, remove the old editing bounds, and verify pan, zoom, and pointer conversion.
2. **Placement and wiring.** Correct actual symbol bounds, placement preview, quick-insert spacing, snapping, and wire-anchor behavior. Test the components shown in the screenshots, then check representative devices across all supported families and verify coverage of the full library.
3. **Drafting controls.** Add or correct rulers, guides, grid settings, coordinate readouts, numeric input, and fit commands.
4. **Sheet layout and export.** Separate print layout from editing limits. Verify physical page dimensions, export bounds, and compatibility with existing projects.

Run the relevant automated tests. Add focused regressions for coordinate round trips, pointer-centered zoom, negative-coordinate placement, actual component bounds, exact wire-anchor alignment, and loading older projects.

Also demonstrate these cases in the running editor:

- Place a large PLC and a motor side by side at readable size. Add other device types. Show that previews match the placement and quick insert does not stack devices.
- Place and wire components beyond the old white rectangle, including at negative X and Y. Move and rotate a wired component, then undo and redo. Verify that all wires remain attached to their intended terminals.
- Pan and zoom while creating a circuit. Verify that rulers, guide positions, cursor coordinates, snap indicators, and the committed connection all agree.
- Resize the window and collapse or reopen the docks. Verify that the editable viewport expands without changing the drawing.
- Save, close, and reopen a free drawing. Verify off-frame positions, wires, guides, and settings. Open an older framed project and verify that its geometry, references, and title block survived.
- Export a framed PDF and verify its physical dimensions. Export the complete drawing and verify that off-frame objects appear. Inspect both for clipped marks or unreadable labels.
- Inspect a dense drawing and report how it behaves during navigation and edits.

Show screenshots of the running editor with the expanded workspace, properly spaced components, attached wires, and active drafting controls. Report the actual root causes, the behavior fixed, the component and drawing coverage checked, and any specific verification still pending. A successful build alone does not complete this task.


OTHER PROMPT 

**Codex: correct the startup, project-creation and example-loading workflows in AdigunEplanAI. Follow Images A, B and C as the visual references for the corresponding states. Preserve existing engineering functionality and the approved interface.**

**1. Startup must show a clean workspace — Image A**

Whenever the user first opens the website, refreshes the page or returns after closing the browser tab, display the clean workspace shown in **Image A**:

- Empty drawing canvas.
- Clean project sidebar with no active project loaded.
- No automatically opened example, previous project or drawing tabs.

Saved projects must remain available, but **do not automatically restore them into the active workspace**. The user chooses what to open.

**2. New Project creates the project structure — Image B**

When the user clicks **New Project** in the top toolbar/menu, create one project and show the sidebar structure illustrated in **Image B**, containing **A1, A2, A3 and A4**.

Do not populate the canvas with an example or create unnecessary blank sheets. Let the user add sheets to the appropriate section using its **+** button.

**3. Adding a sheet follows Image C**

When the user clicks the **+** beside A1, create a real, editable sheet inside A1, following **Image C**. Repeated clicks create additional sheets in that section. Apply the same behaviour to A2, A3, A4 and future sections.

Creating a sheet adds it to the sidebar. **Selecting the sheet opens it in the canvas.** Keep inline renaming, drag-and-drop ordering and the distinction between closing a canvas tab and deleting a sheet.

**4. Warn about unsaved work before leaving**

If the active project has unsaved changes, warn the user before refreshing, navigating away or closing the browser tab. Use the browser-supported unsaved-changes warning where required; browsers control its wording and available buttons.

Provide a working **Save / Save As** action within the application so the user can save before leaving. A successful save must preserve the complete editable project, including its sheets, components, connections and metadata.

After a refresh or a new visit, show **Image A’s clean workspace whether the previous project was saved or not**. Do not interpret this as permission to delete saved projects. The user must be able to reopen a saved project from its saved location through **Open Project**.

**5. Keep examples in the Project Library**

Store example projects in the **Project Library**. Do not open them automatically at startup.

When the user explicitly chooses an example, load an independent, editable project copy with its sheets organised correctly:

- **A1:** Overview, title, contents and general information.
- **A2:** Electrical schematics, circuits and connection documentation.
- **A3:** Panel layouts and physical installation details.
- **A4:** Reports, checks and final documentation.

Each drawing must open on its own proper sheet, under its assigned section. Do not flatten the entire example into one canvas or create separate projects for its sections.

All components and connections must remain editable. Users must be able to modify the example and save it locally as their own project without changing the original library template.

**6. Verify these exact workflows**

Test first visit, New Project, repeated sheet creation, sheet selection, example loading, local save/reopen, refresh and browser-tab closure.

The required sequence is:

**Open website → clean workspace (A) → New Project → project sections (B) → add a sheet → sidebar state (C) → select the sheet → edit its canvas.**

Do not claim completion until the actual interface follows this sequence. If Images A–C are unavailable to you, obtain them before claiming visual conformity; do not invent their appearance.




