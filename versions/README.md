# Earlier versions of published studies

When a study gets a new version, its previous version stays online, unchanged, at `/research/<slug>/v<version>/`
(founder decision, December 13, 2026). Each folder here is a frozen copy of the English study page as it was served,
with the package files it links to, made by `tools/snapshot_version.py` before the new version's changes are applied.

- `versions/<slug>/<version>/` holds the copy; `SNAPSHOT.json` records the version, the date the copy was made and the
  commit it was built from.
- `build.py` serves each copy at `/research/<slug>/v<version>/` with a notice at the top that it is superseded, a link
  to the current version and its revision log, and `noindex` so search engines send readers to the current version.
- Never edit a copy. A correction to an old version is published in the current version and logged on the corrections page.

A new version is due whenever a finding, a published number, a chart or the interpretation changes, or literature is
added that bears on the interpretation. Wording, presentation and link changes keep the version number; they are logged
with their date, and the study page shows "Last revised" from that log.

A version bump or correction that changes a finding, number, chart, interpretation or the literature also gets an `updated` line in its changelog entry (`tools/STUDY-PACKAGE.md`); the revision log (layer 3) then opens with "Latest substantive update, <Month Year>: ..."; nothing is added to the top of the page. Wording-only edits never do.
