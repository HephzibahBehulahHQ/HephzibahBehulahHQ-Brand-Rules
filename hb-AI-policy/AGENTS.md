# Consolidated folder scope

This guidance now applies to this folder in the central foundations repository. The owner authorised consolidation on 12 December 2026. Read the [current root guidance](../AGENTS.md) first. Product application code and deployment remain in their independent repositories. Original upstream wording is preserved in the source snapshots; references to a separate standards repository now mean its matching central folder.

# Repository instructions

Policy: **HB-AI-ENGINEERING-001 · v2.0**

This repository owns reusable AI engineering policy. Start with [README](README.md), then read only the applicable entries in the [policy index](docs/policy-index.md). Follow the [repository ownership standard](standards/repository-ownership.md).

Keep entrypoints short and stable links intact. Product code, checkpoint scripts, tests, deployments, data and assets belong in their product repositories. Preserve unrelated work and use scoped changes on a dedicated branch.

Apply the [token and model rules](policies/model-and-token-efficiency.md), [checkpoint and recovery rules](policies/checkpoint-and-recovery.md), and [continuation and reporting standard](standards/continuation-and-reporting.md). Standing authorization covers routine actions within its stated scope; do not repeatedly ask for it. Runtime permissions, branch protections and explicit user constraints still apply.

For this documentation repository, validate routing links, consistent current versions, requirement coverage and the diff. Do not claim product recovery or application behavior was tested here.
