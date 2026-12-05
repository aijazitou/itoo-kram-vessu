# Changelog

All notable changes are listed here, newest first.

## Unreleased

- 126 more people added from manuscript pages 4 and 5, with notes, places and family links.

## v2.1.0: Member suggestions

- Family members with a personal code can suggest new people and edits of details. Nothing appears in the tree until the admin approves it.
- New "Review suggestions" and "Member codes" screens for the admin.
- A small Cloudflare Worker (`worker/worker.js`) stores waiting suggestions. Free plans only. Setup steps are in `worker/SETUP.md`.
- Photos are not accepted in suggestions.

## v2.0.0: Saved family data

- New people must be connected to someone already in the tree (a parent, spouse or child). The form refuses to save otherwise, and an existing person can't be left with no connection.
- The family data now lives in `data/tree.json`. The admin signs in with a GitHub token and every save is committed to that file. Visitors can read but not edit.
- "Start an empty tree" and "Restore the original family" are hidden from the menu. The code is kept behind a switch.

## v1.1.0: Family tree launch

- Welcome page with a "View the family tree" button.
- Family tree of 110 people across 9 generations, with places, work and bios.
- Person pages with a visual tree of parents, brothers and sisters, spouses and children, plus tappable lists.
- More than one spouse supported, with a clear couple frame and labels.
- Living and passed-away markers, with placeholder portraits.
- Add and edit people, photos, bios and family links. Backup download and load.
- Phone first layout, with a two-column laptop layout.
- Birth year and age are stored for ordering but never shown.
