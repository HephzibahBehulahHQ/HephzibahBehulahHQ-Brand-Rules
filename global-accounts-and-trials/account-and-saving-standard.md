# HB account, saving and shared-computer isolation standard

**Version 2 — explicit owner direction, 20 December 2026. Mandatory for all 24 product repositories.**

Every product must offer the same account behaviour and clear saving choices. A person who signs in after another person signs out must never see that previous person's projects through the application, even on the same computer, browser profile or tab. A screenshot, hidden menu or one successful login does not establish this guarantee.

This is a development reference. Each product owns its implementation, configuration, backend, assets and tests. Neither this notebook nor `hallo` is a runtime dependency or an account service. This standard does not add accounts to the public standards notebook.

## 1. One functional account experience

Use one compact, centred and accessible account dialog with a reachable Close control. Use separate, clearly identified screens for Sign in, Create account, Verify email code, Reset password, Profile and My projects. Preserve the native workspace and product theme. Do not duplicate account buttons, overlap working controls or introduce a second competing account implementation.

The required flow is registration credentials → registration email verification → account created → sign-in credentials → fresh sign-in verification → verified product access. Do not silently substitute automatic sign-in after registration. Restore a valid existing session without sending another email on every page load. Implement recovery, profile changes and sign-out using the real product backend.

Keep English, German, Yorùbá and Nigerian Pidgin functional. Password visibility, back/close, keyboard focus, Escape and phone/short-landscape behaviour must work. Respect the product's language/theme choices. Never put passwords or verification codes in logs, URLs, persisted browser state or test screenshots.

Preserve an unfinished verification challenge across ordinary Close/reopen or refresh without resending mail. Cancel it appropriately on explicit account change/sign-out. Prevent duplicate submissions and POST resubmission on refresh. Display an actual server retry time when supplied; never invent a minute or remove abuse controls to hide an error.

Only verified server authority grants access. A decorative account icon, demo code, local flag, unverified registration or cached identity is not authentication.

## 2. Name the real project and choose the real destination

An unnamed draft may exist while the user works. Its first manual Save must ask for a meaningful name and an explicit destination. Do not silently save an “Untitled” project under a generic Save button. Make Rename and Save as a separate copy discoverable through the existing native menus or shared Save dialog.

| Common action | Required meaning |
| --- | --- |
| Save in this browser | Store the project in this browser profile for the current owner. Explain that clearing site data can remove it. For page-only guests, warn before saving that reloading or closing the page prevents reopening. |
| Save on this device… | Open the system Save As dialog so the user can choose the folder and filename for a native file. Show this action only when a file picker is supported. |
| Save to my cloud | Actual private product storage authorised for this account and project. A sign-in requirement or unavailable backend must be explained truthfully. |
| Download a file | Use this label instead of the device picker action on unsupported browsers. Explain before saving that browser settings control whether a folder prompt appears. |
| Open a file | An explicit user-selected file, validated by the real native importer. |
| Rename | Updates actual project metadata and associated owner-scoped lists; it does not create an unrelated project identity. |
| Save as a separate copy | Creates an independent native project identity only when explicitly selected. |

Use consistent labels and semantics across products. Keep native formats and engines; do not replace them with a generic JSON wrapper that loses content. Display actual format/size limits and validation errors. Do not silently truncate names or content.

The visible project title, native metadata, Recent entry, cloud entry and exported filename must remain consistent after save, rename, reload and reopen. A name must not change only the downloaded filename while leaving the actual project “Untitled”.

Write only to the destination the user selected. A file save must not silently write a browser or cloud copy. Legitimate automatic progress/recovery saving is separate, accurately labelled and owner-isolated; it is not a substitute for the requested manual save.

Show Saving, Saved, Offline, Failed or Unsaved according to the actual operation. Announce success only after durable acknowledgement. An ordinary browser download request does not prove a file was written to a particular operating-system folder. Use a genuine supported file picker when available; otherwise offer a real download with truthful browser-controlled destination wording.

For browser apps, invoke showSaveFilePicker directly from the user’s confirmation gesture, before asynchronous serialization. Suggest the chosen Unicode name and native extension. Cancel must leave the project unchanged and must never trigger a download or a second destination. Report a successful file write only after the writable stream closes. Do not retain or reopen file handles across account changes.

Cloud list/read/create/update/delete and file/avatar operations must enforce stable authenticated user ID, product scope and project/object ownership server-side. Never trust a client-supplied owner or email, or rely on filtering the visible list. Preserve revision/conflict handling; never silently overwrite another project.

## 3. Mandatory logout and same-computer isolation

On logout, account change, revocation or loss of verified authority:

1. Invalidate current authority and advance the identity generation before fallible network cleanup.
2. Stop autosave and subscriptions; cancel or fence all pending loads, writes, avatar decodes, exports and callbacks.
3. Clear or safely redact the previous account's visible canvas, tabs, open project, Recent/cloud lists, previews, profile/avatar, search results, undo/history and terminal/file state.
4. Remove access to that account's in-memory keys and cached private responses. Never render an old user's work while a new identity is still loading.
5. Preserve the previous user's saved work and recoverable draft only in that user's scope. Restore it only after that same user is verified again and chooses to reopen it.

A deliberately saved computer file follows operating system permissions. Anyone who can read the file may explicitly choose Open or Import, including a different signed-in user. Opening it does not grant access to the original owner’s browser workspace, cloud records, credentials or save history. Never auto-open or list another account’s files or retain its file handles.

Every browser project, Recent record, recovery draft, bookmark/note, native tool state and private cache must have an explicit owner/continuity. Partition by stable user ID and product, never by mutable email or an unverified local “signed in” flag. A logout must not turn a member's private workspace into a guest workspace.

Capture the initiating owner and identity generation for asynchronous operations. The sequence A → B → A must still reject an old A response that could overwrite A's newer state. A stale completion must never save into B or announce A's save in B's interface.

Other tabs, Back/Forward cache restoration, page show/hide, focus, visibility changes, reload, offline restoration and session expiry must not reveal stale private content. Conceal stale surfaces and revalidate identity. Cross-tab messages request verification; they do not grant authority. Do not reset the four-minute guest lease during these transitions.

## 4. Guest and legacy recovery cannot leak previous work

A confirmation button alone does not establish who owns a guest or old unassigned draft. The next user must not be able to recover the previous user's project by pressing Import guest draft, Restore, Download recovery or Open Recent.

Bind newly created guest work to its actual continuity. Where a pending guest draft is associated with a first verified owner, keep that binding authoritative and permit only that owner to choose import. Do not silently upload or adopt it. Retire/rotate recovery continuity on logout/account change without restarting the server trial.

Quarantine historical browser records whose ownership cannot be established: retain their bytes, but do not expose titles, previews, imports or exports to an arbitrary later account. Verified recovery must not be replaced with a “Do you want to import?” prompt. Do not delete unknown drafts merely to make a test pass.

An explicit file selected by a user is different from automatic recovery. Downloaded files remain under operating-system permissions; application logout does not erase them or prove disk confidentiality. The product must not automatically list or reopen another account's downloads. Do not claim browser UI isolation provides protection against a machine administrator or unrestricted browser-profile inspection; stronger device confidentiality requires a reviewed per-user protection model.

## 5. Required acceptance matrix for every product

Use two controlled accounts A and B. Separate fixture, real database and real provider/hosted results. Do not certify production privacy from synthetic UI responses alone.

| Test | Required result |
| --- | --- |
| A names and saves a native project to each supported destination | Real metadata, correct format/destination, truthful success; no unselected extra save. |
| Rename, reload and reopen | Chosen title and native content survive; no accidental identity/copy or unrelated overwrite. |
| A saves a native file and signs out | B starts with a clean workspace and no reference to A’s file. B can explicitly select and import the file if the operating system permits access. B still cannot access A’s cloud project. |
| Computer file chooser | Choose a folder, save, reopen the native file, and check its contents. Cancel a second save and confirm no alternate write. In an unsupported browser verify the download explanation. |
| Cancel, offline, storage quota and backend failure | Work remains recoverable; no false Saved; destination is not silently changed. |
| Same ordinary browser: A saves → logs out → B signs in | B sees no A canvas, tabs, projects, Recent entries, previews, profile, history or private results. |
| B tries A's direct project/object ID | Server denies list/read/update/delete/upload access, not merely UI filtering. |
| B opens guest/legacy/recovery controls | No path exposes A's prior drafts, metadata or content. |
| A → B → A with delayed requests/decodes/autosave | Late work cannot overwrite or appear in the wrong session. |
| Two tabs and Back/Forward restoration | Identity is revalidated and stale content concealed; no shared stale workspace. |
| Return to verified A | A's own preserved projects can be reopened; B's remain separate. |
| Registration, fresh sign-in, recovery and logout | Real provider/backend transitions work; no duplicate mail on reopen/refresh. |
| Four languages, themes, keyboard and small/short screens | All account/save actions remain meaningful, reachable and non-overlapping. |
| Trial and expiry | Genuine 240,000 ms server lease, no reload/tab reset, protected actions lock, same-owner draft survives verified resume. |

For games, lessons and verse bookmarks, preserve legitimate native progress/bookmark actions; do not require a project-name popup for every individual learning click. Apply the same owner-isolation and truthful-destination requirements to that data.

## 6. Release and agent reporting

All agents follow this contract; no assumptions or invented completions. A product is complete only after its native behaviour and actual hosted ownership/account checks pass. Record missing services and pending outcomes honestly. Do not offer fake cloud saving, fake verification or a placeholder profile service.

Finish one product through its gates before starting the next. Publish tested bounded improvements progressively under the owner's actual release authority, while keeping incomplete capabilities clearly pending. Preserve normal tests and release protections; never rewrite a prior approval to claim it reviewed different source.

Only one production publisher may operate per repository at a time. Check current main, actual changed-file overlap and queued/running publications; preserve other agents' work. Use the existing serial publisher and reject a stale main revision immediately before deployment. Never force-push over another agent or create a competing deployment pipeline.

A standards-document merge does not implement these behaviours in any product. Each repository needs its own adoption and live evidence.

## Rollout coverage

- **Elektroniker:** AdigunSimulator, AdigunSPs, AdigunElectroCAD, AdigunLightDesign, AdigunOscilloscope, AdigunEplanAI, AdigunPowerLab, AdigunAiAutoCad, AdigunCabinLighting, AdigunMultiEditor, AdigunSpice, AdigunPanelMaster, AdigunElectPlan.
- **Trading:** AdigunGamesBank, AdigunFreeDocEditor, AdigunIoT, AdigunDrawSheet, AdigunGTA2027, AdigunFIFA2027.
- **AI:** AdigunMachineLearning, AdigunTokenCalculator, AdigunCyberSpace.
- **Evangelist:** AdigunBible, Adigun-AiBible.

The same contract applies to future product Studios when introduced. Administration, the corporate site, reference storage and the current public notebook are not extra product-account implementations in this 24-product rollout.
