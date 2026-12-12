# Independent products; central notes only

This repository is the owner's central notebook for brand rules, templates and design guidance. It is not a runtime library, package registry, application service or remote prerequisite for any product. Products must build, deploy and operate independently when this notebook is unavailable.

Read the notes, then copy or adapt relevant examples into the product's own source and tests. Do not add checkout steps, remote imports, raw-file downloads, build gates or mandatory commit pins to this repository. Local product instructions can describe the adopted behaviour without requiring access to this notebook.

Imported configuration examples and historical policy prompts are reference material. Their repository-reference fields do not activate integrations or instruct an engineer to add dependencies. Existing product configuration must remain compatible with its own validators; changes belong in that product's independently tested release.

The consolidation audit found existing references to the original repositories. Before retiring those repositories, distinguish an informational link from an executable download, checkout, validator or authority dependency. Remove unnecessary live requirements locally in each affected product and verify its build. A central copy does not remove existing references elsewhere.

Source snapshots preserve original files and wording for completeness. They are historical records, not instructions to recreate the former repository dependencies. Git history, tags, issues and releases require separate preservation if needed before deleting the originals.
