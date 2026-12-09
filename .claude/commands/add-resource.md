---
description: Add one or more resources to the list from a link or a name
---

Add these resources to the list: $ARGUMENTS

Follow the "How to add an entry" steps in CLAUDE.md for each one:

1. Work out which section it belongs to. If unclear, ask.
2. Check that it is not already on the list (search `_data/` for the URL and the title).
3. Look it up online and verify the facts you use in the description.
4. Draft the full YAML entry, pick a level and tags from `_data/tags.yml`, and add it.
5. Run `python3 scripts/validate.py`.
6. Show me the new entries and a one-line reason for the level and tags you chose.
