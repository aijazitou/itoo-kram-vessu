# Testing checklist

Run this after every change, before creating a release. Test on a phone-sized screen and a laptop-sized screen.

## Opening and layout

- [ ] `index.html` opens `tree.html` on Mugi Itoo (`p109`).
- [ ] Phone (~375px): no horizontal page drag; bio fills screen width without horizontal scroll; only `.ftwrap` scrolls horizontally when needed.
- [ ] Laptop (~1280px): list on the left; header compact; tree and bio span full width on the right.

## Person page (v2.4.0)

- [ ] Order is: photo and name, family tree, "About <Name>" bio, then "Edit details" button below the bio.
- [ ] No status chip, no death year text, no facts grid, no legends, and no bottom relationship lists appear.
- [ ] Living (green) and passed-away (grey) dots and faded portraits appear as expected.
- [ ] Visitors see no "Edit details" button; admin and members see it and open the action menu ("Edit details", "Add spouse", "Add son or daughter", "Link father or mother" when a parent slot is open).

## Linking, editing, delete, and suggestions

- [ ] No "+ Add a person" button in the list and no "Add brother or sister" action.
- [ ] Adding a spouse links existing or creates a new person; no marriage prompt appears when linking parents; mother options match father's spouses (and vice versa); mother-only link works.
- [ ] Adding a child links 0 other parents (no spouse), 1 spouse (single spouse), or prompts for the other parent / "Not listed" (multiple spouses).
- [ ] Parent cannot be younger than child (same year allowed; missing years skipped).
- [ ] Compulsory 4-digit year of birth (not in future) is enforced in form, save, approval, and Worker.
- [ ] Sole-parent delete block names blocking children; confirmation notes deletion cannot be undone.
- [ ] Worker is deployed in Cloudflare before pushing site changes; member suggestions appear in Review and approve/reject cleanly.