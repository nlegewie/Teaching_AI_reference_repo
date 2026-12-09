# How to add or change an entry

All content lives in the `_data/` folder. Each section has its own file. You can edit these files directly on GitHub: open the file, click the pencil icon, make your change, and click "Commit changes".

## The fields

```yaml
- title: Human Compatible            # required
  author: Stuart Russell              # books, podcasts, videos
  year: 2019                          # books, videos
  url: https://...                    # required
  type: book                          # person, research group, newsletter, book, podcast, episode, video, channel
  length: 45 min                      # videos and episodes
  description: >-                     # required: 2 to 4 short sentences
    What it is, who is behind it, and why it is worth your time.
  start_with: A good first piece.     # optional, mainly for people and groups
  level: intermediate                 # required: intro, intermediate, or advanced
  tags: [risk-and-safety]             # required: only tags listed in _data/tags.yml
  top_pick: true                      # optional: shows the entry on the Top picks page
  added: 2026-12-09                   # required: date added
  checked: 2026-12-09                 # date someone last checked the link and description
```

## Things to watch

- **Indentation matters.** Use two spaces, never tabs. Every entry starts with `- ` at the start of a line.
- **Quotes.** If a title contains a colon, put the whole title in double quotes.
- **Tags.** Use only the tags in `_data/tags.yml`. To add a new one, add it there first.
- **Levels.** See the rubric below.

If you make a mistake, the "Validate data" check on GitHub turns red and tells you what is wrong. You can also run it yourself with `python3 scripts/validate.py`.

## Levels: how accessible is it?

The level says how much a reader needs to bring, not how long the resource is.

- **Intro:** written for general readers. It assumes no knowledge of AI or the debates around it, and explains the terms it uses, often through stories and concrete cases. Well-written popular non-fiction (e.g. *Weapons of Math Destruction*, *Chip War*) lands here, as do good explainer videos and podcast episodes.
- **Intermediate:** written for a general audience, but more abstract or argument-heavy. It introduces key terms but moves on quickly, or has sections that get technical or philosophical. Knowing a bit about AI debates helps.
- **Advanced:** written for people who already know the debates and their vocabulary, or for specialists. Insider jargon, dense theory, or technical detail.

When in doubt, ask: could a first-semester student with no interest in tech follow this without looking things up? If yes, it is intro. If they would get the gist but miss some references or arguments, it is intermediate. If they would get lost, it is advanced.

## Writing descriptions

Keep them short and concrete. Say what the resource is, who is behind it, and why a student should care. Mention the author's perspective when it shapes the content, and warn about hurdles like length, jargon, or a paywall.
