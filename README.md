# Hephzibah Behulah — Global Foundations

**[⚡ Elektroniker](https://hephzibahbehulah.com/products?brand=Elektroniker) | [📈 Trading](https://hephzibahbehulah.com/products?brand=Trading) | [🤖 AI](https://hephzibahbehulah.com/products?brand=AI) | [✝️ Evangelist](https://hephzibahbehulah.com/products?brand=Evangelist) | [🏛️ Politics](https://hephzibahbehulah.com/products?brand=Politics)**

A central notebook for the company's brand standards, engineering guidance and copyable product templates. Product applications retain independent repositories, accounts and deployments. The principal public product website remains https://hephzibahbehulah.com/; the existing HQ documentation domain is unchanged.

## Cinematic product landing direction

The owner's 17 December 2026 direction is now recorded in the [cinematic landing contract](global-landing-pages/README.md) and [five brand directions](global-landing-pages/cinematic-brand-directions.md): full-screen moving backgrounds, floating identity, compact working icons and a clean resting screen. Native Studios, learning views, existing features and four-language/theme preferences remain intact. Each product adopts the design separately after a real website preview; updating this notebook does not deploy it to products. The [dated rollout inventory](docs/product-landing-rollout.json) tracks 23 current live products, not a claim that 23 redesigns are complete.

## Fixed homepage and design Studio

The HQ homepage is a fixed-screen workspace: Overview, Five Brands, Standards and How We Build. Read the full guidance in its internal reader without leaving the page. Panels handle long content; the page itself stays fixed on phone, landscape and laptop screens.

Open `/#studio` to preview a landing, sample working interface and components while adjusting the actual colours, typography, spacing and accents. Auto-select accessible palettes, repair text contrast, undo/redo, save locally and import/export JSON or CSS. This is a public local notebook editor; it does not change deployed products, require a product account or invent authentication. Independent production product trials remain governed by their real server-side account contract.

## Standards library

| Folder | Responsibility |
| --- | --- |
| [hb-design-system](hb-design-system/README.md) | Approved identity, tokens, product configuration, menus and Adigun BOT standards |
| [hb-canvas-and-symbols](hb-canvas-and-symbols/README.md) | Large canvases, 100% component scale, pointers, selection, connections and editing |
| [hb-AI-policy](hb-AI-policy/README.md) | Agent governance, security, testing, recovery and collaboration |
| [hb-elektroniker](hb-elektroniker/README.md) | Electrical and electronics engineering brand guidance |
| [hb-trading](hb-trading/README.md) | Trading brand and financial research guidance |
| [hb-artificial-intelligence](hb-artificial-intelligence/README.md) | AI, responsible technology and defensive learning guidance |
| [hb-evangelism](hb-evangelism/README.md) | Evangelist brand, scripture and content guidance |
| [hb-politics](hb-politics/README.md) | Civic education and editorial guidance |
| [global-landing-pages](global-landing-pages/README.md) | Clean cinematic entrances, genuine on-demand learning/media and preserved native Studio entry |
| [design-studio](design-studio/README.md) | Local palette, font and style workbench with JSON/CSS export |
| [global-navigation](global-navigation/README.md) | Company header, five brand links, footer and responsive menus |
| [global-studio-interface](global-studio-interface/README.md) | Fixed device/workspace interface and accessible internal panels |
| [global-accounts-and-trials](global-accounts-and-trials/README.md) | Independent accounts and server-authorised 240-second Studio trial |
| [global-media-and-content](global-media-and-content/README.md) | Genuine recordings, educational landings, captions, downloads and rights |

## Standalone product ownership

Every product owns its complete landing, native Studio, code and content/media/assets/fonts locally. Deleting another company repository must not affect its build or core runtime. [Verify deletion independence](global-landing-pages/product-independence.md) without actually deleting repositories or user data. Brand Rules supplies development guidance only; products never fetch it or another owned product for required implementation or media.

## Using this notebook

Read the applicable notes, then implement and test the approved behaviour inside each independent product repository. Products must not fetch, import, check out or require this notebook to build, deploy or run. It is not a package, service, dependency or mandatory remote authority. No product integration is installed by this consolidation.

[Independent product guidance](docs/product-adoption.md) explains how to use the notes without adding dependencies. Original configuration examples are preserved as historical source material, not active product wiring.

## Consolidation and retirement

All 54 tracked files from the eight source heads are retained as exact [source snapshots](migration/source-snapshots/), with file hashes and original revisions in [the source manifest](migration/source-manifest.json). Working copies live in the named folders above; current entrypoints and links have been consolidated.

Read [the retirement checklist](migration/RETIREMENT.md) before deleting old repositories. Snapshot completeness is distinct from full Git history, tags, issues, releases, Actions configuration and downstream product adoption. Historical snapshots intentionally retain their original wording and source URLs.

## Validation and publishing

Run `python3 scripts/validate_foundations.py`, `python3 -m unittest discover -s tests`, and `python3 scripts/build_site.py --check`. Run `python3 scripts/build_site.py` to regenerate the committed standards website. The single workflow validates PRs and publishes only validated main commits to the existing GitHub Pages site. Its explicit artifact allowlist includes the generated HTML pages, approved assets and unchanged CNAME; source prompts and migration snapshots are not website artifacts. Pages already uses the GitHub Actions source setting. Deployment artifacts expire after one day.

[Agent guidance](AGENTS.md) · [Repository scope](docs/repository-scope.md) · [Live standards](https://hephzibahbehulahhq.hephzibahbehulah.com/standards/) · [Open Design Studio](https://hephzibahbehulahhq.hephzibahbehulah.com/#studio)
