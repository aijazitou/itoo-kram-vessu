# Project rules: Qom-i-ITOO Vessu family tree

These rules apply to every change. Read this file and `TESTING.md` before adding or changing a feature. When the owner gives a new rule, add it here.

## Purpose

Family tree of the Itoo Kram of village Vessu, Qazigund, Anantnag, J&K, India. For members of the Itoo clan only.

## Files

- `index.html`: welcome page with a large, centred "View the family tree" button.
- `tree.html`: the family tree (data, person pages, editing, menu). Opens on the home person.
- `style.css`: styling for `tree.html`.
- `family-tree-backup.json`: copy of the family data.
- All files stay in one folder and work without a build step.

## Design

- Phone first. It must also work on laptops.
- Colours follow Kashmir chinar leaves in autumn: bright orange-red header, warm pale page, golden accents. Do not make the header dark.
- Fonts: Bricolage Grotesque (headings) and Figtree (text).
- Placeholder portraits are the plain standard silhouette: one male (blue), one female (pink with a soft hair outline). No faces, no hairstyles, no ring or dashed line around the picture.
- Living and passed-away people are marked (green dot for living, grey dot and faded portrait for passed away).

## Layout rules

- Phone: the whole page must fit the screen width. Only the family tree box may scroll sideways. Nothing else may make the page wider.
- Person page order: header with photo and name, then the family tree, then facts and bio, then the lists.
- Laptop: the header is compact and left-aligned, the tree spans the full width, and the details sit in two columns below it.
- The laptop list of everyone stays on the left.

## Person page rules

- Every person's page shows spouse, parents, brothers and sisters, and sons and daughters, each person tappable.
- The tree shows parents above, brothers and sisters beside, children below.
- A spouse is shown inside a gold couple frame with a "Husband" or "Wife" label, a deeper gold tile and a thick gold line. Parents are in the same frame labelled "Father" and "Mother". Brothers, sisters and children are plain white tiles with no frame.
- Grey lines mean brothers, sisters and children only. Gold means husband and wife.
- A person can have more than one spouse, shown as "First wife", "Second wife" and so on.
- Half brothers and half sisters are labelled "Half-brother" and "Half-sister".

## Privacy and data rules

- Year of birth and age can be edited but must never be shown anywhere. They are used only to order people.
- The year of death is shown.
- Do not mention the program the tree was originally made in, anywhere in the site, data or documents.
- Unknown names appear as "Name not known".
- The repository stays private. The site must be restricted to the Itoo clan (Cloudflare Access is planned). Do not publish it openly.
- The family data contains personal details. Do not copy it elsewhere without the owner's consent.

## Behaviour rules

- The home page is Mugi Yetoo. The leaf button always goes there. On phones a list button shows everyone.
- Adding a person from a page (spouse, parent, brother or sister, child) fills in the family links automatically.
- Spouse links are always two-way.
- Edits are saved in the browser only. Backup download and load must keep working.
- The menu has an "About this site" link back to `index.html`.

## Connection rule

- A new person can only be added if they are connected to someone already in the tree. A connection is a parent (father or mother), a spouse, or a child.
- The form refuses to save a new person with no connection. The message says to choose a father, mother or spouse, or to add the person from the page of a relative.
- Adding from a person's page (spouse, parent, brother or sister, son or daughter) always satisfies the rule, because the link is filled in automatically.
- An existing person cannot be edited so that they end up with no connection at all (no parents, no spouse and no children).
- The only exception is the very first person in an empty tree.
- The rule is checked twice: when the form is saved and again inside the save function, so no other route can skip it.
- This rule keeps people who are not part of the Itoo family from being added as stray entries. It does not check whether a person really belongs to the clan; that needs the approval step planned for the online version.

## Masked features

- "Start an empty tree" and "Restore the original family" are hidden from the menu for now. Members must not be able to wipe or reset the tree.
- The code is kept. Setting `SHOW_RESET_TOOLS` to `true` in `tree.html` shows the two buttons again. While it is `false`, the actions also do nothing if called.
- "Download a backup file" and "Load a backup file" stay visible.

## Writing rules

- Plain, short sentences. Sentence case. Buttons say what they do.
- Text uses the spelling already in the data (both "Yetoo" and "Itoo" appear). Do not "correct" names without the owner's approval.

## Versioning

- Versions look like `v1.2.0`. A new feature raises the middle number and resets the last to 0. A fix raises the last number. A major redesign raises the first number.
- Commit as often as needed. Create a release only when a feature is finished and `TESTING.md` passes.
- Release title format: `v1.2.0: Short feature name`. Release label: None.
- Update `CHANGELOG.md` with each release.

## Process for every change

1. Read this file and `TESTING.md`.
2. Make the change.
3. Run the checks in `TESTING.md` and report what was checked.
4. Update this file if a new rule was agreed.
5. The owner commits, pushes and creates the release.

## Open items

- Sign-in with Cloudflare Access (owner will set up later).
- Shared online tree with approval of new people (not built yet).
- "Suggest a change" button (not built yet).
