# Changelog

All notable changes are listed here, newest first.

## v2.4.0: Simpler person page and descendant-first linking

- Removed the living/passed-away status chip and death year text from the person page while keeping `born`, `died`, and `deceased` in data/editing and keeping living/passed-away dots on avatars.
- Removed birthplace, work, and place of death from the person page (kept in the Edit form) and removed the legends and bottom relationship lists.
- Placed the "Edit details" button below a full-width bio on both phone and laptop, visible only to signed-in admin and members.
- Replaced direct edit launch with a compact "Edit details" action menu ("Edit details", "Add spouse", "Add son or daughter", and "Link father or mother").
- Removed "+ Add a person" from the list and removed "Add brother or sister"; new people are added as children or spouses, and parents are linked without a marriage prompt.
- Constrained linked parent pairs to spouses of the other parent and supported 0, 1, or multiple-spouse selection when adding a child.
- Removed Ahmad Bhat and linked Ahad Bhat (`p10`) as child of Karim Itoo (`p92`) for adoption bio notes.
- Updated `worker/worker.js` for v2.4.0 suggestions and link validation.

## v2.3.0: Search and link people

- Added search-and-link pickers, spouse/parent filters, age checks, and member link suggestions.

## v2.2.0: Year of birth and delete rule

- Standardised surname to "Itoo", made year of birth compulsory, and added sole-parent delete protection.

## v2.1.0: Member suggestions

- Added member codes, suggestion submission via Cloudflare Worker, and admin review/approval.

## v2.0.0: Saved family data

- Stored family data in `data/tree.json` with GitHub commits and connection checks.

## v1.1.0: Family tree launch

- Launched welcome page, family tree, person pages, visual tree, and backup tools.