# Protocol files

- `protocol.md`: protocol PF72, approved by a human editor on December 30, 2026 and fixed in that form before the locked run.
- `MANIFEST-PF72.txt`: the manifest of the fixed files with their SHA-256 values: the protocol, the program, its tests and its inputs. `.ots` files are the OpenTimestamps proof of the manifest (`protocol.md.ots` is a copy). To verify: check `sha256sum` of the files against the manifest lines, then run `ots verify MANIFEST-PF72.txt.ots`.
- What was known before: the monthly counts were seen before the burst rule was written, and the daily counts before the bars, labels and month table were chosen. This is a retrospective description (evidence class D). The timestamp shows that nothing changed afterwards, not that the method was chosen blind.
- One exception to the protocol's rule of showing each table with and without burst days was approved in writing for Table 4 only, because the kept data cannot separate burst days in July, September and November 2010.

These files are never edited. Any change would be a new, dated amendment.

Paths that begin `explore/`, `gates/`, `protocols/`, `tools/` or `data/` refer to our internal research record, which is not public. The programs are published under `code/` with the same contents.

Section 8 lists words the page may not use as claims ("users", "payments", "purchases"). We read it as a ban on claiming them. The page uses such words only to say what a transaction is not, in linked titles, and for one attributed forum post.
