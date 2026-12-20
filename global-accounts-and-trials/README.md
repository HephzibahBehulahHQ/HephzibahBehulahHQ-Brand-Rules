# Independent product accounts and the four-minute Studio trial

## Required behaviour

Public landing pages, educational introductions and films remain free. Entering the real Studio begins one 240,000 ms guest lease. Reload, Back/Forward, ordinary re-entry and another tab do not restart it. At expiry, lock actual capture/run/edit/export and asynchronous completion paths until a real verified registration/sign-in flow grants product access. Preserve the mounted draft/capture. Keep existing authenticated users and original session deadlines intact.

## Server and client responsibilities

Reuse a validated native product provider and backend. Keep product membership, data, session authority and deployment independently scoped. Do not use a corporate account as an unverified substitute or store management/service secrets in browser code.

The backend owns the guest start and absolute expiry. Use an atomic first-start claim and a persistent same-origin installation identifier where applicable. Client countdowns use server lifetime reduced by request time and monotonic elapsed time. Revalidate on reload/focus and before private operations; unsigned cached state never grants access. Anonymous storage cannot guarantee one trial across all devices or after the user erases all storage.

Race-safe sign-out clears/invalidate client authority before fallible follow-up status work. Fence stale requests/ticket updates across tabs. Broadcasts request validation; they are not credentials. Fail closed on forged, expired, malformed or unverified state. Do not discard the user's draft when locking or reauthenticating.

Keep passwords/OTPs out of logs, URLs and persisted browser state. HttpOnly cookies and opaque product tickets have different security properties; report which is actually used. Do not claim a browser-only countdown secures a private API.

## Admin session controls

Registered users, evidenced active sessions, paused future sign-ins and revoked sessions are different states. Product-scoped remote sign-out requires a real session identifier, server-side revocation checks, an authenticated Admin adapter and an audit reason/result. Never label current-tab logout as universal remote revocation. Protect configured owner accounts and test using synthetic sessions rather than real users.

## Acceptance and evidence

Verify real server 240,000 ms issuance and real elapsed expiry; replay/reload/tab/direct-entry no-reset; actual workspace/pending-task lock; verified resume/draft preservation; sign-out and stale-response failures. Separately label fixture tests and actual provider/hosted tests. A source candidate or passing fixture is not a deployed account service. Do not send real-user OTPs during automated acceptance or enable a prepared gate before its backend works.

A created or unverified account alone is not authority: only a real product-server verified access grant unlocks the Studio.

## Latest mandatory account, saving and same-computer standard — 20 December 2026

Follow the [HB account, saving and shared-computer isolation standard](account-and-saving-standard.md) in every product. The owner explicitly requires one consistent functional account experience across all 24 products, meaningful project naming/renaming, explicit browser-device/cloud/file destinations and no previous-user projects visible after logout—even on the same computer/browser.

Clear prior-owner surfaces and fence stale work; preserve saved projects only for their verified owner. A generic guest/legacy import confirmation is not proof of ownership and must not expose another user's draft. Run the same-browser A → logout → B, direct-ID, delayed-response, cross-tab and recovery tests in the standard before certification. Public lessons remain free and the original server-authoritative four-minute trial remains unchanged.

This notebook records the rule only. Products implement it independently and report their own actual verification; no shared account runtime or automatic consumer adoption is created here.
