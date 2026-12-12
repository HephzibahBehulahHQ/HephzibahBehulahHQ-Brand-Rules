# Universal product template

This is a product-neutral configuration contract, not a finished UI package or deployment. Copy `product.config.json` to a product repository and supply that product's identity, division, links, capabilities and integrations. The approved corporate and division tokens remain in `tokens/`.

## What every adopting product must decide

- Product and division identity, repository and public links.
- Which approved languages, themes and accessibility features it actually supports.
- Whether Adigun BOT is enabled and which documented product capabilities it exposes.
- Whether accounts, guest access, local saving, cloud saving or administration are enabled.
- Whether a server-side AI endpoint, product action adapter, Supabase project or Cloudflare deployment exists.

Use `null` or `false` for unavailable capabilities. Never use a template value to imply that an unimplemented backend, account system, translation, action or deployment exists.

## Product-owned public showcase data

The optional `publicShowcase` object in `product.config.json` is the product-owned source for its public global/brand card and landing-page handoff. Validate it with the [public showcase JSON Schema](public-showcase.schema.json). The template defaults to `unpublished`; an empty or invalid object must never appear on a public page.

- **live** requires the verified product landing URL and workspace URL, fully reviewed English, German, Yorùbá and Nigerian Pidgin headline/summary/action copy, a real poster, and a product snapshot video. `pointerVisible` must be `true`; the clip must show real use of the current product build. The public company page links to the product landing page; only the product landing page links into its existing workspace.
- **comingSoon** requires four-language copy, a real poster and a coming-soon ad video; the workspace URL must be `null`. Do not claim the product is available. A future product can be announced without inventing a usable workspace.
- **unpublished** is the safe default. URLs, copy and media must remain `null` until an owner-reviewed release has verified their content, rights and destinations.
- Media paths are relative to the product repository root. A release synchronizer must resolve them against the exact product commit, verify that every file exists and record the immutable commit and content hashes in the global release manifest. Never fetch mutable `main` assets at visitor runtime.
- The global and Admin views consume the same validated public catalog snapshot. Admin-only status, security data, user records and approvals stay in the protected Admin system and never enter the public product manifest.

Adding this object defines the data contract; it does not create the sync workflow or prove that any product has adopted it. Adoption and end-to-end publication must be verified product by product.

## Shared interface and BOT contract

Use approved visual tokens and assets. Keep controls accessible and truthful. If the product includes Adigun BOT, follow the [component standard](../../components/AdigunBot/README.md): the backend stays server-side, actions use typed schemas, permissions are checked, consequential changes are previewed and confirmed, and product-native undo/redo is preserved where supported.

## Repository ownership

The `product.repository` field is the exclusive destination for application code, tests, product docs and deployment workflows. `references` are read-only standards. Inspect local work before migration, preserve history, and never re-clone over local work or force-push.

## Examples

Product-specific settings belong in named examples. See [AdigunSPs](examples/adigun-sps.config.json) for a PLC product with account, guest-session and cloud-storage settings. Those values are not defaults for other products.

## Delivery

Document only verified functionality, including setup, architecture, security, limitations, test evidence and deployment status. A configuration file or successful build is not proof of a working product.
