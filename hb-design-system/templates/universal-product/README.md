# Universal product configuration — consolidated edition

Schema version4 records the central repository and separate folder paths. The original version3 configuration, named SPs example and guide remain byte-identical in the migration source snapshots. This is a configuration template, not an installed account backend, runtime package or product release.

## Files

- [Product configuration](product.config.json): product-neutral settings to complete in the consuming product. Disabled features remain disabled until a real validated integration exists.
- [SPs reference configuration](examples/adigun-sps.config.json): a named configuration example; it does not change or certify the independently deployed SPs product.
- [Public showcase schema](public-showcase.schema.json): the preserved public catalogue contract.

## Adoption

Resolve and record a real immutable central commit in the consuming product’s adoption record. The references object keeps repository identities separate from foundationPaths; do not treat a folder URL as a repository identifier. Keep the product’s schema/validator consistent with the adopted version. A legacy validator expecting version3 must be explicitly migrated and tested, not bypassed.

Copy only needed templates/assets into the product repository. Keep its models, users, providers, secret values, tests and deployment independent. The requirements section records the owner’s mandatory interface/trial rules; it does not falsely enable an unconfigured service.

Use the [global navigation](../../../global-navigation/README.md), [fixed Studio](../../../global-studio-interface/README.md), [account/trial contract](../../../global-accounts-and-trials/README.md) and [canvas standard](../../../hb-canvas-and-symbols/README.md). Preserve truthful available/unpublished status, reviewed media rights, implemented locales and actual supported BOT capabilities.

[Global adoption procedure](../../../docs/product-adoption.md) · [Original version3 source](../../../migration/source-snapshots/hb-design-system/templates/universal-product/README.md)
