# Project rules: Qom-i-ITOO Vessu family tree

These rules apply to every change. Read this file and `TESTING.md` before adding or changing a feature. When the owner gives a new rule, add it here.

## Purpose

Family tree of the Itoo Kram of village Vessu, Qazigund, Anantnag, J&K, India. For members of the Itoo clan only.

## Files

- `index.html`: welcome page with a large, centred "View the family tree" button.
- `tree.html`: the family tree (person pages, editing, menu). Opens on the home person. It contains no family data.
- `data/tree.json`: the family data. This is the single source of truth. The site loads it when it opens.
- `style.css`: styling for `tree.html`.
- `worker/worker.js`: the Cloudflare Worker that holds suggestions waiting for approval. `worker/SETUP.md` explains how to set it up.
- `CONTEXT.md`: the running memory of the project: current state, decisions, open questions and a dated log of each discussion. Update it after every discussion, so nobody has to read old chats.
- `family-tree-backup.json`: a spare copy of the family data.
- No build step. The site must be opened from a web address (GitHub Pages), because it loads `data/tree.json`; it does not work when opened as a file.

## Design

- Phone first. It must also work on laptops.
- Colours follow Kashmir chinar leaves in autumn: bright orange-red header, warm pale page, golden accents. Do not make the header dark.
- Fonts: Bricolage Grotesque (headings) and Figtree (text).
- Placeholder portraits are the plain standard silhouette: one male (blue), one female (pink with a soft hair outline). No faces, no hairstyles, no ring or dashed line around the picture.
- Living and passed-away people are marked with a green dot for living and a grey dot with a faded portrait for passed away.

## Layout rules

- Phone: the whole page must fit the screen width without horizontal dragging. Only the family tree box may scroll sideways; the bio fills the screen width with no horizontal scroll.
- Person page order: photo and name, family tree, then "About" bio with the "Edit details" button below it.
- Laptop: the header is compact and left-aligned, the list stays on the left, and the tree and bio span full width on the right.

## Person page rules

- No status chip or death year is displayed on the person page; `born`, `died`, and `deceased` remain stored and editable in the Edit form, and passed-away status is shown by the grey dot and faded portrait.
- Birthplace, work, and place of death appear only in the Edit form, not on the person page.
- No legends are shown under the tree or bio.
- Separate Parents, Brothers and sisters, and Sons and daughters lists are removed from the person page; relationships appear in the visual family tree.
- The tree shows parents above, brothers and sisters beside, and children below.
- A spouse is shown inside a gold couple frame with a "Husband" or "Wife" label, a deeper gold tile, and a thick gold line. Parents are in the same frame labelled "Father" and "Mother".
- Grey lines mean brothers, sisters and children only. Gold means husband and wife.
- A person can have more than one spouse, shown as "First wife", "Second wife" and so on.
- Only signed-in admin and signed-in members see "Edit details". Tapping "Edit details" opens a compact menu: "Edit details", "Add spouse", "Add son or daughter", and "Link father or mother" (when a parent slot is open).

## Privacy and data rules

- Year of birth, year of death, and age must never be shown on the person page. Birth year is used only to order people.
- Do not mention the program the tree was originally made in, anywhere in the site, data or documents.
- Unknown names appear as "Name not known".
- The family data contains personal details. Do not copy it elsewhere without the owner's consent.

## Behaviour rules

- The home page is Mugi Itoo (person p109). The leaf button always goes there. On phones a list button shows everyone.
- There is no "+ Add a person" button in the main list; new people are added as a child or spouse from a relative's menu.
- There is no "Add brother or sister" action; siblings are added as children of the parent(s).
- Spouse links are always two-way. A spouse's natal parents and siblings are not added through the spouse link.
- Backup download must keep working for everyone. Backup load is for the admin only.
- The menu has an "About this site" link back to `index.html`.

## Year of birth rule

- The year of birth is compulsory whenever a person is added or edited, by the admin or in a member's suggestion. The form refuses to save without it, and it must be four digits and not in the future.
- If the exact year is not known, an approximate year is entered. The form says so.
- The form explains that the year is never shown on the site and is used only to keep the family in chronological order.
- The rule is checked in the form, inside the save function, when the admin approves a suggestion, and in the Worker.

## Delete rule

- Only the admin can delete a person. Members cannot. A deleted person is gone: there is no restore option.
- The admin is asked to confirm. The message says it cannot be undone.
- If the person has children, they stay in the tree as long as they have another parent listed. The link to the deleted person is removed.
- A person cannot be deleted while any child has no other parent. The admin must delete those children first. The message names them.

## Linking people rules

- New people are added as a spouse or child (descendant-first model); parents are linked from existing people rather than created as new entries via "Add parent".
- No "Are they married?" prompt is shown when linking parents.
- Either a father or a mother can be linked first, and a person can have only a mother linked without a father (existing single-parent records remain intact). When a father is chosen, mother choices are limited to that father's spouses (and vice versa).
- Search and pick lists match any part of a name or father's name, showing "Son of …" / "Daughter of …" or "Wife of …" / "Husband of …" without birth years or places.
- Spouse picker hides the person, their ancestors, descendants, and current spouses, and allows cousin marriages without warning.
- Adding a son or daughter links to this parent only if there is no spouse, links both if there is one spouse, and asks who the other parent is (or "Not listed") when there are multiple spouses.
- Age rule: a parent cannot be younger than their child (same year allowed; missing years skipped).

## Connection rule

- A new person must be connected to someone already in the tree (exception: the very first person in an empty tree).
- An existing person cannot be edited so that they end up with no connection at all (except when alone in the tree).

## Masked features

- "Start an empty tree" and "Restore the original family" are hidden from the menu while `SHOW_RESET_TOOLS` is `false`.

## Saving and admin rules

- Visitors can only read the tree.
- Only the admin can commit changes to `data/tree.json` on branch `main` via the GitHub API.
- If a save fails, the site warns, keeps `dirty` state, and retries on the next change.

## Suggestions and approval

- Signed-in members with a personal code can suggest new people, edits, or links. Nothing changes the tree until the admin approves it.
- When the Worker changes, update Cloudflare first (Edit code, Deploy) and push the site afterwards.

## Naming standard

- The surname is spelled "Itoo" (not Yetoo, Yatoo or Eatoo).

## Versioning

- Versions look like `v1.2.0`. Update `CHANGELOG.md`, `PROJECT_RULES.md`, `CONTEXT.md`, and `TESTING.md` with each release.