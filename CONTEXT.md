# Project context

This file is the project's memory. Update it after every discussion, so we do not need to go back through old chats. Rules that were agreed also go in `PROJECT_RULES.md`. Newest entries are at the bottom of the log.

## Current state (5 December 2026)

- Released: v2.1.0 (member suggestions). Earlier: v2.0.0, v1.1.0.
- Unreleased: 126 people from manuscript pages 4 and 5; compulsory year of birth; delete rule (see the log).
- The fixed `tree.html` is on GitHub (confirmed 5 December 2026: the file downloaded from GitHub is identical to the tested one). The year of birth rule and the delete rule are live.
- The live data has 255 people. 176 have no year of birth; each is asked for one when edited. 123 people have only one parent listed, so the delete rule will often ask for children to be deleted first.
- Surname: all names now say "Itoo" (62 places, all were "Yetoo"; no Yatoo or Eatoo existed). Needs the renamed `data/tree.json` to be pushed.
- Worker: now refuses suggestions with no year of birth. Needs the new `worker/worker.js` pasted into Cloudflare (Edit code, Deploy).
- The first 110 people: 74 have no year of birth. The compulsory year rule asks for one when each is edited.

## Decisions made

- Delete exists for the admin only (button inside the edit form). It stays as it is. Members cannot delete. No restore: deleted is deleted. A confirmation message is enough.
- Children stay if at least one parent remains. If the person is the only parent of a child, the children must be deleted first.
- Adding a spouse from existing members already works (dropdown in the form). It stays as it is.
- Year of birth is compulsory for add and edit, for admin and for member suggestions. It is never shown. If unknown, enter an approximate year.
- Every feature needs the full `TESTING.md` run, not only the new feature's checks. Anything that could not be checked automatically is listed for the owner to test by hand.
- `CONTEXT.md` is updated with everything we discuss.

## Open questions

- Deleting a person can leave a spouse with no connection (for example a wife with no parents and no children listed). Should that be blocked, as the connection rule does for edits? Not decided, so not built.
- Suli (Sultan Ahmad) and five children are held back until confirmed.
- Manuscript pages 1 to 3 are still to be added.
- Names have not been standardised yet (page 5 draft sheet "Names to standardise").
- `README.md` says to keep the repository private. `PROJECT_RULES.md` says privacy is on hold and the repository is public. These disagree; owner to decide which is right.
- Privacy (private repository and Cloudflare Access) is on hold.

## Discussion log

### 5 December 2026

- Asked for: `CONTEXT.md`; rule that every change updates `PROJECT_RULES.md` and that all features are re-tested; three features (delete a member, compulsory year of birth, add a spouse from existing members).
- Found: delete and the existing-member spouse picker already exist, so they were left alone.
- Built: compulsory year of birth (form, save function, approval), and the sole-parent delete block (button and delete function).
- Tested with a scripted browser simulation (jsdom, GitHub and Worker mocked): 47 checks passed, covering the new rules and the existing behaviour (boot, every person page, privacy of the birth year, edits, connection rule, visitor and member limits, approval, spouse picker, spouse labels).
- Not tested here, for the owner to check by hand on a phone and a laptop: the look of the form message and the layout on a phone, the real GitHub save and commit, the real Worker, the confirm and alert dialogs in a real browser, the test lines in `TESTING.md` for phone and laptop layout.
- Release: not created. Suggested version v2.2.0 when the owner has run the hand checks.

### 5 December 2026 (later)

- Owner reported that a member could add a person without a year of birth. The copy of `tree.html` uploaded was still the old one, so the fix had not been deployed. Added a second check in `sendProposal`. 48 checks pass. Owner to deploy the new `tree.html` and check that the label says "Year of birth (required)".
- Owner approved changing all spellings of the surname (Yetoo, Yatoo, Eatoo) to "Itoo". The live `data/tree.json` (236 people) was not uploaded, so the change is NOT yet applied. Wrote `tools/rename_surname.py` (dry run by default, backup on apply). Tested on a copy of the 110-person data.
- The older 110-person data had only "Yetoo" (about 70 names) and "Itoo". "Yatoo" and "Eatoo" are expected in the 126 people from pages 4 and 5.

### 5 December 2026 (evening)

- Owner downloaded the project files from GitHub and uploaded them. `tree.html`, the rules, the testing checklist, the changelog, `CONTEXT.md` and the rename script match what was tested, so the fix is deployed.
- The upload had no `data/` or `worker/` folder, only the older 110-person backups. Owner to download `data/tree.json` and `worker/worker.js` from GitHub (Raw) so the surname rename and the Worker check can be done.

### 5 December 2026 (night)

- Owner uploaded `data/tree.json` (255 people), `worker/worker.js` and `worker/SETUP.md`.
- Surname: dry run, then applied. 62 words changed in 61 fields (59 names and 2 bios), all "Yetoo". The one remaining "yetoo" is an internal person ID, left alone on purpose. Checked: same number of people, links, years and photos untouched, only the surname differs, Windows line endings kept, no broken links. The script was improved to keep line endings.
- Worker: added the compulsory year of birth for add and edit. 16 Worker checks passed with a mock storage. Not tested against the real Cloudflare Worker.
- Full site run against the real renamed data: 48 of 48 passed.
- To do by the owner: push `data/tree.json` to GitHub; paste the new `worker/worker.js` into Cloudflare and deploy; then test by hand (see below).
- Hand tests: as a member on a phone, add a person without a year (refused, message shown); with a year (arrives in Review suggestions); approve it; check the home page still opens on Mugi Itoo; check the list shows 255 people (256 after the test person, delete it afterwards if you like).

### 5 December 2026 (spouse and parent picking)

- Owner reported: "Add a spouse" and "Add a parent" always ask for a name, even when the person is picked from the tree using the list at the bottom of the form. Wanted: one name box with a drop-down of people already in the tree, plus an option to add a new name.
- Cause found in the code: both buttons always open the "new person" form. The "Spouses" list at the bottom only adds extra spouses to the new person, so picking someone there still needs a name. This is a gap in the earlier note that "adding a spouse from existing members already works": that was true only for the edit form.
- Decisions (owner's answers):
  - New way of adding: tap "+ Add a spouse" (or parent, brother or sister, son or daughter) and see one search box. Typing shows people already in the tree. Tapping one links them at once, with no form and no name asked. The last item is "+ Add '<typed name>' as a new person", which opens the full form with the name filled in. Search box with a tappable list, not a drop-down. Typing matches any part of the name and also the father's name.
  - Each person in the list shows "Son of …" or "Daughter of …" (no place).
  - Spouse list hides: the person's own parents, children, brothers, sisters, current spouses, and people of the same gender. No warning for cousins (allowed in many cultures).
  - Parent list shows only the right gender (father male, mother female) and hides the person's own children and all descendants (no loops).
  - If the picked spouse already has a spouse: ask, then add as an additional spouse after confirmation.
  - If the child already has two parents, the "Add a parent" button disappears.
  - A parent can't be younger than the child. The check is skipped when either has no year of birth. The message can't show the years.
  - Linking an existing person is allowed without forcing a year of birth.
  - The same search box is also used in the Edit form for Spouses, Father and Mother.
  - The Spouses list is removed from the "Add a spouse" and "Add a parent" forms.
  - The gender in the new person form is chosen automatically.
  - Members: "leave as it is for now" (no change to what members can do).
  - Release: v2.3.0, separate from the year of birth and delete changes.
- Age rule decided: refuse only when the parent is strictly younger than the child (for example parent 1990, child 1985). The same year is allowed. Skipped when either year is missing.
- Members (changed): members should be able to link a spouse, parents and so on. They submit a suggestion and the admin approves it. This needs a new kind of suggestion in the Worker (a "link"), so the Worker must be updated in Cloudflare again.
- Parent who already has a different spouse: owner noted the child may be from an earlier marriage (for example Ali is Zeba's son from her first husband, and she later married Ghulam). So "is the parent" and "is married to" must be asked separately. Proposal made, waiting for the owner's OK.
- Marriage question for a picked parent: owner agreed. Picking a parent only makes them father or mother. The site asks "Are X and Y married to each other?" only when the child already has the other parent and the two are not already spouses. If either has another spouse, the same box says Yes will add an additional spouse.
- Owner asked for Worker update steps (Worker first in Cloudflare, then the site).
- New concern: a person can have biological parents and also adoptive parents, so more than two parents. Today a person has at most two parents (the site and the Worker both cap it at two). Proposal made: keep `parents` for biological parents and add a separate list for adoptive parents. Questions asked, nothing decided yet.
- Still to confirm: the member link suggestion, the brother or sister and son or daughter pickers, and the adoption design.
