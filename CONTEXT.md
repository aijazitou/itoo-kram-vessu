# Project context

This file is the project's memory. Update it after every discussion, so we do not need to go back through old chats. Rules that were agreed also go in `PROJECT_RULES.md`. Newest entries are at the bottom of the log.

## Current state (6 December 2026)

- Updated to v2.4.0: simplified person page (removed status chip, facts block, legends, and bottom relationship lists; full-width bio with "Edit details" button below it; compact "Edit details" action menu), descendant-only new people with spouse-linked entries, removed "+ Add a person" and "Add brother or sister", removed marriage prompt, and enforced parent-spouse pairing.
- Ahmad Bhat is removed and Ahad Bhat (`p10`) is linked as child of Karim Itoo (`p92`) with an adoption note in the backup data; apply the matching patch to `data/tree.json` before pushing.
- Worker (`worker/worker.js`) is updated for v2.4.0 and must be deployed to Cloudflare before pushing site files.

## Decisions made

- Person page displays photo, name, visual family tree, bio, and "Edit details" button below the bio—no status chip, no death year text, no facts block, no legends, and no bottom relationship lists.
- Bio is full width on phone (no horizontal scroll) and full width under the tree on laptop.
- "Edit details" is visible to signed-in admin and members only and opens a menu: "Edit details", "Add spouse", "Add son or daughter", and "Link father or mother".
- Removed "+ Add a person" from the list and removed "Add brother or sister".
- Removed the "Are they married?" question; mother choices are constrained to the chosen father's spouses (and vice versa), allowing either parent to be linked first or a mother-only link.
- Child creation links 0 other parents if no spouse, 1 spouse if single spouse, or prompts for the other parent / "Not listed" if multiple spouses.

## Open questions

- Deploy and hand-test v2.4.0 Worker and site on phone and laptop.
- Continue adding remaining manuscript pages (1–3) and name standardisation ("Names to standardise").
- Revisit repository visibility / Cloudflare Access when ready.

## Discussion log

### 6 December 2026 (v2.4.0)

- Applied v2.4.0 design and linking rules across `style.css`, `tree.html`, `worker/worker.js`, `PROJECT_RULES.md`, `CONTEXT.md`, `CHANGELOG.md`, and `TESTING.md`.
- Removed Ahmad Bhat and linked Ahad Bhat (`p10`) to Karim Itoo (`p92`).