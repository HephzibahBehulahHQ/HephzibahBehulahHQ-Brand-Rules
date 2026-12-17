# Mandatory product review and release gate

Owner instruction, 17 December 2026: these requirements apply to every product and brand without needing repetition. They are release gates, not optional styling advice. Implement and verify one product at a time; a standards merge or another product's success does not certify adoption. Preserve good existing content and native capabilities.

Copy the [local evidence template](templates/product-release-evidence.json) and [validator](templates/product-release-gate.mjs) into the product. Adapt evidence to its actual implementation, use product-local paths and run the local release command from its own checkout. Never fetch this notebook at build/runtime or make another owned repository a gate dependency. Keep the product's production merge/deployment pipeline blocked until every applicable pre-release item has genuine evidence. Owner-private review previews may be published with pending review gates so the owner can inspect the real candidate; they are not production sign-off. The supplied strict template starts pending; do not silently waive a requirement. A different implementation can satisfy the gate but must document equally concrete evidence.

| Required gate | Evidence needed | Verification |
| --- | --- | --- |
| Clean cinematic entrance | Full-screen suitable motion/still fallback, minimal resting copy, floating functional controls; owner reviews actual website | Manual + layout/media checks |
| Product-specific education | Selective improvement of weak content: actual purpose, concrete task, steps, real inputs/objects, expected native output and truthful scope; retain good content | Manual content review + result checks |
| Actual native learning | That product's own real simulator/canvas/editor/engine and controls, with observable native output; bounded learning view permitted; no generic imitation or decorative activity advertised as native | Native model/editor tests + browser interaction |
| Functional controls | Menus/icons, search with actionable results, scene selection, open/close, keyboard/touch and focus return; no dead controls | Automated where practical + manual |
| Native Studio/data preservation | Genuine local Studio, preserved engineering model, existing projects, save/reopen/export and no silent overwrite by lessons | Native tests + actual workflow evidence |
| Four languages/themes | EN, DE, YO and PCM common instructions/actions, meaningful selection, persistence across landing/Studio/reload; working themes | Browser checks + language/content review |
| Standalone local build/runtime | Own landing, Studio, code, content, media, fonts, lock/build config; no required cross-owned imports, assets, packages, redirects, symlinks or submodules; company/brand views local | Local dependency audit + isolation build/browser checks |
| Backend ownership | All required account/API implementation, configuration and migrations owned by this product repo; no mandatory service implemented solely in another owned repo; disclose shared-provider/schema/lifecycle uncertainty | Source/config audit + actual service verification |
| Privacy/authentication | Existing real authorization enforced, owner-scoped data and no cross-user leakage; never fake login, trial, save or backend responses as production proof | Security tests + real authorized workflow |
| Licensed local media | Correct local licences/provenance for scene, movie, fonts and product recordings; distinguish concept art from actual footage and model output | Licence audit + asset/network checks |
| Responsive/accessibility/motion | Visible reachable controls and footer at phone/short-landscape/laptop/wide/zoom; accessible names/focus/contrast; reduced motion, pause and no unexpected audio | Browser geometry/hit tests + manual accessibility/media checks |
| Free services | No purchase, paid plan, billing increase or unapproved metered service | Configuration review |
| Interactive owner review | Real website preview; approval covers the exact new design and educational content being released; appearance approval does not approve unseen content or unverified auth/backend | Explicit owner review evidence |

## Local enforcement and honest limits

Use `node scripts/product-release-gate.mjs --report` while preparing work and `node scripts/product-release-gate.mjs --release` before merge/deployment. The supplied script reads `development/release-gate.json`; a local `--manifest=` path is supported. Wire the strict command into the product's own existing release publisher. The validator rejects missing/duplicate gates, pending or blocked release statuses, missing check/reviewer records and missing or external evidence paths. It validates records; it does not certify that an assertion is true, replace human review, run arbitrary recorded commands, or automate subjective design judgment. Do not turn a fixture, screenshot, green build or historical documentation claim into live backend proof.

Keep test evidence, review scope and remaining limits explicit. A product without a required backend may document that factual scope; do not invent one. A product with a native simulator/canvas must integrate it genuinely. If any requirement cannot be met, record pending/blocked status and finish that dependency before release. Product source and data must not be deleted to prove isolation.

After an authorised release, record the exact deployed revision, existing pipeline/deployment result and actual public route/core behavior separately. Do not claim live publication from a commit, draft PR or green build. Do not claim complete deletion-independence while required backend/schema/credential/lifecycle paths remain unverified.
