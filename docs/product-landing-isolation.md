# Remaining product isolation inventory

Dated 17 December 2026. This is a read-only planning inventory for the remaining 22 live products while the first AdigunSPs design is under owner review. No production product redesign, provider setting, credential or customer data was changed. Raw source, secret values and account records are not included.

The machine-readable evidence is [product-landing-isolation.json](product-landing-isolation.json). It records exact Git tree/blob identifiers, inspected paths, local routes, backend sources and work required before each release.

## Coverage and limits

All 22 public root URLs returned HTTP 200. The inventory inspected 250 selected manifest/entry/navigation files and 101 selected account/Worker/config/migration files. Git trees were not truncated. This is not a full scan of every source file, a browser verification of every native Studio, or a provider account/security audit. A zero in a sampled reference list does not certify independence. Native implementation/media path lists are capped, and tracked media counts include source assets rather than an active-runtime census.

20 sampled products retain corporate links or unresolved shell references that must be traced and replaced by local brand/company views. No explicit required cross-owned runtime import was established in the selected files; this is a bounded observation, not proof that none exists elsewhere. No Git submodules or symlinks appeared in the inspected repository trees.

## Shared managed backend finding

Eight of these product clients reference managed Supabase project `fqcbfnktdvqojyezxeis`, also used by AdigunSPs. Product-specific private schemas, account Workers/Functions and migrations appear in several repositories. Shared provider infrastructure is distinct from a required service implemented only in another owned repository. The per-product audit must still verify schema ownership, credential scopes, Worker imports/configuration, deployment lifecycle and local migrations. The selected source checks resolved 18 relative backend imports to files in the same source trees and confirmed 13 configured Worker entry files locally. No selected Worker entry or relative import was missing under the checked patterns. This confirms those particular implementation paths, not all backend dependencies. No product has deletion-independence sign-off. Historical “dedicated project” wording is insufficient evidence of isolation.

## Rollout planning

| Product | Local entry observed | Backend sources inspected | Next verification |
| --- | --- | ---: | --- |
| adigunEplanAI | `#studio`, `#studio/indicator`, `#studio/eng0601` | 3 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunSimulator | `#studio`, `#studio/divider`, `#studio/led` | 9 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunLightDesign | `#workspace`, `#studio-demos`, `#studio-faq` | 5 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunCabinLighting | `/studio/?account=1`, `/studio` | 7 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunElectroCAD | `#studio` | 6 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunPowerLab | `#workspace` | 3 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunAiAutoCad | `#studio` | 9 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunTokenCalculator | `#studio` | 4 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunOscilloscope | `#studio` | 3 | Localise brand navigation; verify native route and backend lifecycle |
| Adigun FreeDocEditor | `/#studio` | 6 | Localise brand navigation; verify native route and backend lifecycle |
| Adigun GamesBank | `#studio`, `#studio?game=game24`, `#studio?game=game3` | 7 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunBible | `/studio`, `#studio`, `#studio/orbit` | 3 | Verify native route, local media and backend lifecycle |
| Adigun-AiBible | Inspect native entry | 3 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunCyberSpace | `#studio/academy`, `#studio/learn`, `#studio/labs` | 4 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunMachineLearning | `#studio` | 7 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunDrawSheet | `#studio`, `#studio/architecture`, `#studio/workflow` | 3 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunPanelMaster | `#studio` | 9 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunMultiEditor | `#studio` | 3 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunIoT | `#studio` | 3 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunSpice | `#studio`, `/#studio`, `/best-spice-simulator` | 4 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunElectPlan | `#studio` | 0 | Localise brand navigation; verify native route and backend lifecycle |
| AdigunGTA2027 | Inspect native entry | 0 | Coordinate with game owner; five games/five live city pilots, Hannover pending |

Before each new product design release: vendor licensed local scenes/fonts/films; retain its actual Studio; verify four languages/themes, account/search controls and genuine project save/reopen/export; block other owned repositories and verify local build/core behavior. Where backend authorization is required, use the actual independently owned service, never a simulated login or bypass.

The AdigunSPs product design remains unmerged under draft PR476. The other 22 product landing designs were not changed by this inventory.
