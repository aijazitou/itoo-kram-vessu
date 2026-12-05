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
- `family-tree-backup.json`: an older copy of the family data, kept as a spare.
- No build step. The site must be opened from a web address (GitHub Pages), because it loads `data/tree.json`; it does not work when opened as a file.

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
- IMPORTANT: the repository and GitHub Pages site are currently public, so `data/tree.json` can be read by anyone with the link. The site is meant for the Itoo clan only. Restricting access (private repository and Cloudflare Access) is planned and must happen before real private details are added.
- The family data contains personal details. Do not copy it elsewhere without the owner's consent.

## Behaviour rules

- The home page is Mugi Yetoo. The leaf button always goes there. On phones a list button shows everyone.
- Adding a person from a page (spouse, parent, brother or sister, child) fills in the family links automatically.
- Spouse links are always two-way.
- Backup download must keep working for everyone. Backup load is for the admin only.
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

## Saving and admin rules

- Visitors can only read the tree. The Add, Edit, Delete and Load-a-backup buttons are hidden for them, and the code refuses those actions too.
- Only the admin can change the tree. The admin signs in from the menu by pasting a GitHub access token. The token is kept only in that browser (localStorage) and must never be written into any file, committed, or shared.
- Each save by the admin is one commit to `data/tree.json` on branch `main`, using the GitHub API. The admin reads the data through the API, so changes show at once. Visitors see them after GitHub Pages rebuilds, usually within a minute or two.
- If a save fails, the site says so and keeps retrying on the next change. The browser warns before leaving with unsaved changes.
- The token should be a fine-grained token limited to this one repository, with "Contents: Read and write" only, and it should expire (for example after 90 days).
- Photos are stored inside `data/tree.json` as small pictures (about 360 pixels). Keep them small. If the file grows past about 1 MB, move photos to separate files.
- Planned next step: when more people need to add details, use an approval flow (a small relay that creates a request for the admin to approve) and keep the same data file.

## Suggestions and approval

- Family members can suggest changes only if the admin gave them a personal member code. One code per person. The admin can remove a code at any time.
- Members can suggest a new person or an edit of details. They cannot delete anyone, load backups, or add photos. Photos are never sent with a suggestion; the admin adds them.
- A suggestion never changes the tree. It waits in a private list on Cloudflare (Workers KV) until the admin approves it. Only the admin can approve or reject.
- Approving applies the change in the admin's browser and saves it to `data/tree.json` with the admin's GitHub token. The Worker never receives that token. The Worker uses a separate secret, ADMIN_KEY, for the review list and member codes.
- The connection rule applies to suggestions too. The Worker refuses a new person with no parent, spouse or child link, and the admin's approval checks it again against the current tree. A suggestion that points to someone who is no longer in the tree cannot be approved and must be rejected.
- The review screen does not show anyone's year of birth. For edits it only says that the year of birth changed.
- A suggestion is kept (not deleted) if saving to GitHub fails during approval.
- Everything uses free plans only: GitHub Pages and Cloudflare Workers and KV. Do not add anything that needs a paid plan.
- `WORKER_URL` in `tree.html` holds the address of the live Worker. If it is ever emptied, the site works as before and members cannot sign in.
- A member code works on any number of devices. There is no device limit, by choice, to keep things simple. A code that has spread is handled by removing it and creating a new one. Every suggestion still needs the admin's approval.
- The Worker's settings live in Cloudflare, not in the repository: the KV binding named `KV`, the variable `SITE_ORIGIN`, and the secret `ADMIN_KEY`. Never write `ADMIN_KEY` or any token into a file.

## Naming standard

- The surname is spelled only "Itoo" (not Yetoo or Yatoo). Muhammad variants are written "Mohd". Ghulam variants are written "Gh.". Abdul is written in full.
- "Begum" is added only to a woman who has no surname (for example Jana Begum). A woman who already has a surname keeps it (for example Inunnoor Rasool Itoo).
- Pet names and notes from the manuscripts go in the bio (for example "Known as Momi").
- Adopted sons and ghar damaad keep their own family surname (for example Akbar Bhat, Kud Dar, Shaban Bhat), and their children use it too.
- Existing people were not renamed yet. A list of suggested renames is in the page 5 draft sheet "Names to standardise".

## Manuscript data

- Pages 4 and 5 of the manuscripts were added in one batch (126 people). A spare copy of the data from before is `tree-backup-before-pages-4-5.json`.
- Held back until confirmed: Suli (Sultan Ahmad) and his five children (Mohd, Zeba, Saja, Mala, Taja). He may be a ghar damaad married to Sara Begum, daughter of Ramzan (son of Mohd).
- Pages 1 to 3 are still to be done.

## Writing rules

- Plain, short sentences. Sentence case. Buttons say what they do.
- Do not change existing names without the owner's approval. Older entries still say "Yetoo"; new entries follow the naming standard.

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

- Privacy (private repository and Cloudflare Access): ON HOLD by the owner's decision, to keep the project simple for now. It is not dropped. Revisit it before adding sensitive details, before many people use the site, or when the approval flow is built. Until then, do not add anything to the tree that the owner would not be comfortable having public.
- Cloudflare Access sign-in for the whole site (part of the privacy item above).
- Suggestions and approval: live since v2.1.0.

## Ideas not built (only if needed)

- Move photos out of `data/tree.json` into separate files if the file grows past about 1 MB.
- Member codes with an expiry date, a "last used" date, or a limit on sign-ins.
- Phone notification when a suggestion arrives (for example ntfy.sh).
- Hide "Load a backup file" from the admin menu as well, if it is not needed.

## Current version

- v2.1.0: Member suggestions. Earlier: v2.0.0 Saved family data, v1.1.0 Family tree launch.
