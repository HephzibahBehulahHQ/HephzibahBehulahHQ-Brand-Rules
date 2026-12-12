# Hephzibah Behulah — Global Foundations

**[⚡ Elektroniker](https://hephzibahbehulah.com/products?brand=Elektroniker) | [📈 Trading](https://hephzibahbehulah.com/products?brand=Trading) | [🤖 AI](https://hephzibahbehulah.com/products?brand=AI) | [✝️ Evangelist](https://hephzibahbehulah.com/products?brand=Evangelist) | [🏛️ Politics](https://hephzibahbehulah.com/products?brand=Politics)**

A central notebook for the company's brand standards, engineering guidance and copyable product templates. Product applications retain independent repositories, accounts and deployments. The principal public product website remains https://hephzibahbehulah.com/; the existing HQ documentation domain is unchanged.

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
| [global-navigation](global-navigation/README.md) | Company header, five brand links, footer and responsive menus |
| [global-studio-interface](global-studio-interface/README.md) | Fixed device/workspace interface and accessible internal panels |
| [global-accounts-and-trials](global-accounts-and-trials/README.md) | Independent accounts and server-authorised 240-second Studio trial |
| [global-media-and-content](global-media-and-content/README.md) | Genuine recordings, educational landings, captions, downloads and rights |

## Using this notebook

Read the applicable notes, then implement and test the approved behaviour inside each independent product repository. Products must not fetch, import, check out or require this notebook to build, deploy or run. It is not a package, service, dependency or mandatory remote authority. No product integration is installed by this consolidation.

[Independent product guidance](docs/product-adoption.md) explains how to use the notes without adding dependencies. Original configuration examples are preserved as historical source material, not active product wiring.

## Consolidation and retirement

All 54 tracked files from the eight source heads are retained as exact [source snapshots](migration/source-snapshots/), with file hashes and original revisions in [the source manifest](migration/source-manifest.json). Working copies live in the named folders above; current entrypoints and links have been consolidated.

Read [the retirement checklist](migration/RETIREMENT.md) before deleting old repositories. Snapshot completeness is distinct from full Git history, tags, issues, releases, Actions configuration and downstream product adoption. Historical snapshots intentionally retain their original wording and source URLs.

## Validation and publishing

Run `python3 scripts/validate_foundations.py`, `python3 -m unittest discover -s tests`, and `python3 scripts/build_site.py --check`. Run `python3 scripts/build_site.py` to regenerate the committed standards website. The single workflow validates PRs and publishes only validated main commits to the existing GitHub Pages site. Its explicit artifact allowlist includes the 47 HTML pages, approved assets and unchanged CNAME; source prompts and migration snapshots are not website artifacts. Pages already uses the GitHub Actions source setting. Deployment artifacts expire after one day.

[Agent guidance](AGENTS.md) · [Repository scope](docs/repository-scope.md) · [Live standards](standards/index.html)
