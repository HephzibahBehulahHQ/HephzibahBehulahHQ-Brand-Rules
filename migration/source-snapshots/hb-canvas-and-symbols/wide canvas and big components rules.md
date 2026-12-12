canvas behaviour rule AGENTS.md

Category 1: Viewport, HUD & Floating UI Architecture

• Viewport Lock & 90% Open Canvas: Lock html, body, and #studioto 100vwby 100vh( overflow: hidden, zero scrolling) with the CAD workspace occupying 100% of the screen ( z-index: 1). Keep at least 90% of the canvas completely unobstructed by eliminating bulky sidebars and persistent text dashboards.
• Minimalist Floating HUD: Use pointer-events: noneon HUD containers ( pointer-events: autoon interactive controls). Place 3–4 compact single-line telemetry pills in the top-left, icon-only utility buttons ( ?, Fit to Screen, Settings) in the top-right, a low-profile component palette dock ( max-height: 76px) at the bottom-center, and primary simulation controls ( Run/Stop, Reset) in the bottom-right.
• Compact Floating Property Inspector: Double-clicking any placed component opens a small, contextual glass popover right near the cursor to edit its designator ( R1, U1) and engineering value ( 10kΩ, 100uF, 5V) without opening a large side panel.

Category 2: 100% Ergonomic Component Scale (Zero-Zoom Workflow)

• Default 1.0xReadability: Every component dragged or placed onto the canvas must instantiate at 100% full ergonomic world-space scale at the default 1.0xzoom level—never scaled down to miniature thumbnails.
• Standardized Minimum Dimensions: Standard 2-terminal components (resistors, capacitors, inductors, diodes, sources) must span 96pxin 120pxlength ( 5–6major grid units at 20pxgrid spacing). Multi-pin ICs, transistors, and logic gates must scale dynamically so adjacent pins are spaced at least 20px– 24pxapart.
• Library vs. Canvas Decoupling: Scale component previews down ( scale(0.5)or SVG viewBoxfit) only inside the bottom component library dock. When placed onto the workspace canvas, normalize all existing and future parts to their true 1.0engineering scale.

Category 3: Canvas Navigation, Grid & Selection Engine

• Infinite Pan & Cursor-Anchored Zoom: Support smooth infinite panning via Middle-Mouse drag (or Space + Left-Drag) and mouse-wheel zooming anchored directly to the mouse cursor position. Include a Fit to Screen (F key) shortcut that centers and frames the entire circuit.
• Adaptive Engineering Grid & Strict Snapping: Render an adaptive two-tier grid (20px major grid, 10px minor grid that fades smoothly when zoomed out). Enforce strict grid snapping (20px default) on all component origins, terminal pins, and wire vertices so pins never misalign.
• Multi-Select & Standard CAD Shortcuts: Support rectangular drag-selection on empty canvas to select multiple parts and wires at once. Implement standard CAD keyboard controls: R to rotate 90°, X / Y to mirror/flip horizontally or vertically, Ctrl+C / Ctrl+V to copy-paste, Ctrl+D to duplicate, Delete / Backspace to remove, and Ctrl+Z / Ctrl+Y for a full command-based Undo/Redo history stack.

Category 4: Terminal Pins & 90° Orthogonal Auto-Routing

• Generous Pin Hitboxes & Visual Affordance: Give every component terminal an invisible interactive hit-radius of 14px (28px diameter) so users can click and start wires effortlessly at 1.0x zoom without pixel-hunting. Hovering near any pin must display a crisp magnetic snap ring (8px–10px radius) and switch the cursor to crosshair.
• 90° Manhattan Wire Routing: Replace diagonal/freeform lines with crisp 90° horizontal and vertical orthogonal wire routing (L-shape or Z-shape), allowing the user to press Spacebar while routing to toggle the elbow bend direction. Auto-terminate the wire immediately upon clicking a destination pin.
• Automatic Junction Dots & Net Merging: When a wire terminates onto the middle of an existing wire segment, automatically render a solid junction dot (•) and merge both segments into the same electrical net. Crossing wires without a junction dot remain electrically isolated.
• Real-Time Orthogonal Rubber-Banding: Dragging a placed component must keep all connected wires attached, dynamically stretching and re-routing them orthogonally in real time without breaking circuit connections."
