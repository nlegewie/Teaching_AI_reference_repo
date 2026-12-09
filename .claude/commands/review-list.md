---
description: Check every entry for dead links and outdated descriptions
---

Review the list for freshness. Scope: $ARGUMENTS (if empty, review all of `_data/`).

For each entry:

1. Open the link. Note whether it still works and still points to the right thing.
2. Check whether the description is still accurate. Typical changes: a person changed jobs, a newsletter stopped publishing, a book has a new edition, a podcast ended.
3. Note anything a student should know now that the description misses.

Then give me one table with the columns: entry, status (ok / changed / broken), and suggested fix.
Do not edit anything yet. After I approve, apply the fixes, update `checked` dates, and run `python3 scripts/validate.py`.

Finally, look at the balance of the list. Tell me which perspectives or topics seem under-represented, and suggest three to five candidates to fill the gaps.
