clean up order 
Audit the entire repository and treat our current codebase as the baseline production state. Perform the following tasks directly without creating backups, patches, or archive folders:

1. **Update Documentation & Prompts:**
   - Rewrite `README.md`, project prompts, and all related documentation to accurately reflect the current state of the project.
   - Update all counts and descriptions (such as the exact number of project examples, components, pages, and features) to match what actually exists in the codebase right now.

2. **Aggressive Repository Cleanup:**
   - Identify and permanently delete all unused files, temporary files, unused images, videos, dead code, old notes, and leftover assets that are not actively imported or required for the website to build and run.
   - Ensure the directory structure is clean, minimal, and well-organized.
   - Verify that the build and runtime functionality remain 100% intact after deletion.

3. **Security & Privacy Audit:**
   - Scan the entire repository for any exposed secrets, API keys, tokens, `.env` files, personal data, or confidential information, and remove them immediately.
   - Ensure `.gitignore` properly excludes all sensitive and temporary files.

4. **Finalize & Set Repository to Private:**
   - Commit the cleaned state cleanly.
   - If you have CLI/API access (e.g., `gh repo edit --visibility private`), set the repository visibility to **private**. If you do not have permission to change repository visibility, provide the exact terminal command or steps for me to do it manually.

Confirm once all tasks are complete and provide a brief summary of what was updated and removed.
