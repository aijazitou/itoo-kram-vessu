# Project context

This file is the project's memory. Update it after every discussion, so we do not need to go back through old chats. Rules that were agreed also go in `PROJECT_RULES.md`. Newest entries are at the bottom of the log.

## Current state (5 December 2026)

- Released: v2.1.0 (member suggestions). Earlier: v2.0.0, v1.1.0.
- Unreleased: 126 people from manuscript pages 4 and 5; compulsory year of birth; delete rule (see the log).
- The data file `data/tree.json` and `worker/worker.js` were not part of the latest upload. Work on them needs them to be uploaded again.
- The first 110 people: 74 have no year of birth. The compulsory year rule asks for one when each is edited.

## Decisions made

- Delete exists for the admin only (button inside the edit form). It stays as it is. Members cannot delete. No restore: deleted is deleted. A confirmation message is enough.
- Children stay if at least one parent remains. If the person is the only parent of a child, the children must be deleted first.
- Adding a spouse from existing members already works (dropdown in the form). It stays as it is.
- Year of birth is compulsory for add and edit, for admin and for member suggestions. It is never shown. If unknown, enter an approximate year.
- Every feature needs the full `TESTING.md` run, not only the new feature's checks. Anything that could not be checked automatically is listed for the owner to test by hand.
- `CONTEXT.md` is updated with everything we discuss.

## Open questions

- Run `tools/rename_surname.py` on the live `data/tree.json` (dry run first). The script lists look-alike spellings it did not change, for example "Etoo". Owner to say whether to include them.
- Deleting a person can leave a spouse with no connection (for example a wife with no parents and no children listed). Should that be blocked, as the connection rule does for edits? Not decided, so not built.
- `worker/worker.js` should refuse suggestions with no year of birth. Not done yet (file not available).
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
