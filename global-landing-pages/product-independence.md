# Standalone products — deletion independence

The owner explicitly requires each product to remain buildable and functional if any other company repository is deleted. This applies to landing pages, Studios, code, learning material, films, media, fonts, configuration and saved-work flows. This repository is a development notebook, never a production dependency.

## Required local ownership

- Keep the product's actual landing and native Studio implementation in its own repository. Studio entry, back navigation, examples and help resolve to that same application's local routes; do not redirect to another product or the company platform to supply a missing interface.
- Copy or vendor the appropriately licensed implementation, identity files, fonts, content and media the product needs. Include provenance and licences locally. Do not fetch a mutable template, rule, catalogue, film, logo or font from another owned repository/site at build or runtime.
- Keep build scripts, lockfiles, deployment configuration and required product-specific server source local. Do not use another owned checkout, submodule, cross-repository symlink, required shared package or mandatory reference-repository pin. Standard third-party dependencies may be pinned normally; they do not justify a dependency on another company product.
- Each product owns its own accounts, backend contract, storage and secrets. Do not merge identity stores or use another product's credentials. A local landing must not invent sign-in or a browser-only replacement for a real backend.
- Do not direct a visitor to another product to obtain the promised local capability. Keep the five brand icons and company information functional in local information views. Do not send visitors to the Global site or another owned product/repository to supply those views. Required legal/licence attribution and ordinary contact/social references remain informational; preserve licence obligations.

## Verification

Build from only the product's checkout and its locked third-party dependencies. Run its landing/Studio tests with the other owned checkouts unavailable and network access to other owned repositories and asset hosts blocked. Verify that native entry/return, real learning controls, local project creation/save/reopen/export, preferences, films and fonts still work. Do not test isolation by deleting other repositories or user files.

Record any optional external provider separately from a company-repository dependency. A verified boundary is not a guarantee that a third-party account service operates offline. Preserve honest capability limits, and do not call a product independent while its entry or core content still redirects elsewhere.

Use the notebook as design guidance during development. A product does not download this document, execute this repository's scripts, or require it to remain available after adoption.
