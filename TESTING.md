# Testing checklist

Run this after every change, before creating a release. Test on a phone-sized screen and a laptop-sized screen. Tick each item or note what failed.

## Opening the site

- [ ] `index.html` shows the welcome page with the centred "View the family tree" button.
- [ ] The button opens `tree.html`.
- [ ] `tree.html` opens straight on Mugi Itoo's page.
- [ ] The leaf button returns to Mugi Itoo. On a phone the list button shows everyone.
- [ ] "About this site" in the menu returns to the welcome page.
- [ ] The browser console shows no errors.

## Phone layout (about 375 px wide)

- [ ] The page fits the screen width. It cannot be dragged sideways.
- [ ] Only the family tree box scrolls sideways, and it starts centred on the person.
- [ ] Long names and bios wrap and do not widen the page.
- [ ] Buttons are easy to tap.

## Laptop layout (about 1280 px wide)

- [ ] The list of everyone is on the left, the person on the right.
- [ ] The header is compact. The photo does not fill the screen.
- [ ] The tree spans the width. Facts and bio are on the left, lists on the right.

## Person page

- [ ] Order is: photo and name, family tree, facts and bio, then lists.
- [ ] Parents, brothers and sisters, spouses and children appear in the tree and in the lists.
- [ ] Tapping anyone opens their page.
- [ ] A spouse sits in a gold frame with "Husband" or "Wife", and never looks like a sibling.
- [ ] A person with two spouses shows "First wife" and "Second wife" (try Ismail Itoo or Karim Itoo).
- [ ] Half brothers and half sisters are labelled.
- [ ] Empty sections say so, for example "No sons or daughters listed".
- [ ] Living and passed-away people are marked correctly.

## Privacy rules

- [ ] No birth year and no age appear anywhere (header, facts, list, tree, forms for picking people).
- [ ] The death year still shows for people who passed away.
- [ ] Search the page text for the original program's name. It must not appear.
- [ ] The surname appears only as "Itoo" in names and bios. Search the data file for "Yetoo", "Yatoo" and "Eatoo"; none must be found.

## Editing

- [ ] Add a person from the list, then delete them.
- [ ] Add a spouse, parent, brother or sister, and son or daughter from a person's page. Links are correct on both people.
- [ ] Edit a person's details, bio and year of birth. The year of birth is saved but not shown.
- [ ] Add a photo. It appears everywhere that person appears. Remove the photo and the placeholder returns.
- [ ] Saving with an empty name is refused with a clear message.
- [ ] Saving with an empty year of birth is refused, for a new person and for an edit. The message says the year is never shown and an approximate year is fine.
- [ ] The form field is labelled "Year of birth (required)" and has the same explanation under it.
- [ ] A year that is not four digits, or is in the future, is refused.
- [ ] Editing an older person with no year asks for one before saving.
- [ ] A year of death earlier than the year of birth is refused.

## Visitor and admin (needs the site on its web address)

- [ ] As a visitor (not signed in): no "+ Add a person", "Edit details" or "+ Add" buttons are visible, and the menu shows "Admin sign-in" and no "Load a backup file".
- [ ] A wrong token in "Admin sign-in" is refused with a clear message.
- [ ] A correct token signs in. The Add and Edit buttons appear.
- [ ] Saving a change shows "Saved to the family tree on GitHub" and creates a commit that changes `data/tree.json`.
- [ ] After about two minutes, a different phone (visitor) shows the change.
- [ ] Turn off the internet, save a change: a clear error appears, and the next change retries.
- [ ] "Sign out of admin" hides the edit buttons again.
- [ ] The token is not present in any repository file.
- [ ] The ADMIN_KEY is not present in any repository file.

## Suggestions and approval (needs the Worker set up)

- [ ] A visitor sees "Member sign-in" and no add or edit buttons.
- [ ] A wrong member code is refused with a clear message.
- [ ] A member's suggestion with no year of birth is refused in the form and nothing is sent.
- [ ] Approving a suggestion that has no year of birth is refused and the suggestion stays in the list.
- [ ] A suggestion sent without a year of birth is also refused by the Worker itself (not only by the form), for a new person and for an edit.
- [ ] A correct code signs the member in and shows the add and edit buttons. There is no Delete button, no photo buttons, and the Save button says "Send for approval".
- [ ] A new person with no connection is refused in the form.
- [ ] After a member sends a suggestion, the tree is unchanged and no commit appears on GitHub.
- [ ] As admin, the menu button shows a dot and "Review suggestions (N)".
- [ ] Each card says who sent it and what would change. No birth year is shown.
- [ ] Approve adds or edits the person, creates one commit to `data/tree.json`, and the card disappears.
- [ ] Reject removes the card and changes nothing.
- [ ] "Member codes" can create, copy and remove a code. A removed code stops working.
- [ ] If saving to GitHub fails during approval, the suggestion stays in the list.
- [ ] With `WORKER_URL` empty, the site works as before and shows no member options.

## Delete rule

- [ ] As admin, Delete asks for confirmation. Cancel keeps the person.
- [ ] Deleting a person whose children all have another parent works. The children stay, linked to the other parent only.
- [ ] Deleting a person who is the only parent of a child is refused. The message names the children.
- [ ] After deleting those children, the parent can be deleted.
- [ ] A deleted spouse disappears from the other spouse's page. There are no broken links anywhere.
- [ ] Each delete makes one commit. There is no restore option anywhere.
- [ ] A visitor and a member see no Delete button.

## Search and link people (v2.3.0)

- [ ] "+ Add spouse" opens a search box. The spouse list has only people of the other gender and hides the person, their ancestors, descendants, brothers, sisters and current spouses.
- [ ] Each row says "Son of …" or "Daughter of …". No birth year or place is shown.
- [ ] Typing part of a name, or part of a father's name, narrows the list.
- [ ] Tapping a person links them at once, with no name or year asked. The page shows them. One commit is made.
- [ ] Picking someone who already has a spouse (or for a person who has one) asks first. Cancel keeps the list open and changes nothing. "Yes, add" adds an additional spouse ("Second wife").
- [ ] "+ Add '<name>' as a new person" opens the form with the name filled in, the gender chosen, no Spouses list, and still needs a year of birth.
- [ ] "+ Add parent": only the right gender is listed, and the person's descendants are not. A parent younger than the child is refused with the dates message (no years shown). The same year is allowed. A missing year skips the check.
- [ ] Picking a parent when the child has another parent asks "Are X and Y married to each other?". Yes links them as spouses. No links only the parent. No question when they are already married.
- [ ] "+ Add parent" disappears when a person has two parents.
- [ ] Brother or sister: only people with no parents are listed. The picked person gets the same parents. No button when the person has no parents.
- [ ] Son or daughter: a child with no parents gets this person, plus the spouse if there is one. With two spouses it asks who the other parent is. A child older than the parent is refused.
- [ ] Edit form: Father, Mother and Spouses are tap-to-choose boxes with × to remove. Saving keeps the links on both people.
- [ ] Editing a person so that a parent becomes younger than a child is refused. An older entry that already breaks the rule (Ahad Bhat) can still be edited for other fields.
- [ ] As a member: the same search box works. A link is sent as a suggestion, the tree and GitHub are unchanged, and the Review screen shows a clear card, for example "Add Zeba as mother of Ali" with "Married to each other: Yes/No".
- [ ] Approve applies the link and makes one commit. Approving a link to a deleted person is refused and the card explains why.
- [ ] A new person added as a parent through "+ Add as a new person" asks the marriage question first, and the answer is kept when a member sends it.
- [ ] A visitor can't open the search box.

## Connection rule

- [ ] "+ Add a person" from the list with no father, mother or spouse chosen is refused with the connection message.
- [ ] The same form with a father, mother or spouse chosen saves.
- [ ] Adding a spouse, parent, brother or sister, or son or daughter from a person's page saves without extra steps.
- [ ] Editing a person and removing all their links is refused, unless they have children.
- [ ] With `SHOW_RESET_TOOLS` set to `true`, after "Start an empty tree" the first person can be added without a connection. Set it back to `false` afterwards.

## Masked features

- [ ] The menu does not show "Start an empty tree" or "Restore the original family".
- [ ] The menu still shows the backup download, backup load and "About this site".

## Data and backup

- [ ] The list shows the expected number of people (110 at the start, 255 on 5 December 2026) and loads from `data/tree.json`.
- [ ] "Download a backup file" works.
- [ ] "Load a backup file" restores the tree from that file.
- [ ] Reloading the page keeps saved changes (they come from `data/tree.json`).

## Before a release

- [ ] Everything above passes.
- [ ] `PROJECT_RULES.md` is up to date.
- [ ] `CHANGELOG.md` has an entry for the version.
