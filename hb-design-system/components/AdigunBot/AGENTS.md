# Consolidated folder scope

This guidance now applies to this folder in the central foundations repository. The owner authorised consolidation on 12 December 2026. Read the [current root guidance](../../../AGENTS.md) first. Product application code and deployment remain in their independent repositories. Original upstream wording is preserved in the source snapshots; references to a separate standards repository now mean its matching central folder.

# Adigun BOT component agent guidance

Read the component README and the four focused standards before modifying this component contract.

- Keep the floating UI non-modal on desktop unless a small-screen presentation requires otherwise.
- Do not claim product tools, live state, AI backends, Cloudflare, Supabase or persistence work without product-specific evidence.
- Product adapters must expose only registered, schema-validated, authorized tools with preview, confirmation and undo where supported.
- Preserve the reusable contract; domain capabilities belong in the corresponding product adapter.
- Follow the global policy for security, testing, approvals, source control and reporting.
