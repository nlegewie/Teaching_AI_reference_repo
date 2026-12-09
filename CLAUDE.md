# Instructions for Claude

This repository is a curated list of resources about AI for students. Nico (Prof. Dr. Nicolas Legewie, University of Münster) maintains it. GitHub Pages turns it into a website with Jekyll.

## Where things live

- `_data/*.yml`: **the content.** One file per section (`people.yml`, `books.yml`, `podcasts.yml`, `videos.yml`). Edit these to add or change entries.
- `_data/tags.yml`: the allowed topic tags. Do not invent tags in entries. Propose a new tag to Nico first, then add it here.
- `_data/categories.yml`: the sections of the site. To add a section, add a line here, create `_data/<name>.yml`, and copy `books.html` to `<name>.html` and change the name inside.
- `*.html` and `about.md` in the root, `_layouts/`, `_includes/`, `assets/`: the website. Only change these when asked.
- `scripts/validate.py`: checks the data. Run it after every change.

## Entry format

```yaml
- title: Name of the person, group, book, podcast, or video
  author: For books, podcasts, videos (optional for people)
  year: For books and videos (optional)
  url: https://...
  type: person | research group | newsletter | book | podcast | episode | video | channel
  length: For videos and episodes, e.g. "45 min" (optional)
  description: >-
    Two to four short sentences. What it is, who is behind it, and why a student
    should care. Say where the author is coming from if it matters.
  start_with: A good first piece (optional, mainly for people and groups)
  level: intro | intermediate | advanced
  tags: [tag-from-tags-yml, another-tag]
  top_pick: true   # only if Nico says so
  added: YYYY-MM-DD
  checked: YYYY-MM-DD
```

## How to add an entry

1. Open the link (WebFetch or browser) and read about the resource. Never write a description from memory alone. If you cannot verify a fact, leave it out.
2. Draft the entry in Nico's voice (see below) and add it to the right file. New entries go at the end of the file unless Nico asks otherwise.
3. Set `added` and `checked` to today's date.
4. Run `python3 scripts/validate.py` and fix any errors.
5. Show Nico the new entry before committing.

## Choosing the level

Apply the rubric in CONTRIBUTING.md ("Levels: how accessible is it?") strictly. The level is about accessibility only, not length. Well-written popular non-fiction that needs no prior knowledge is intro; reserve intermediate for material that is more abstract, argument-heavy, or partly technical. In your summary to Nico, give one sentence explaining each level you chose.

## Writing style for descriptions

Use the `my-writing-style` skill if it is available (casual professional register). The short version:

- Short sentences, active voice, plain words. Address the reader as "you" when it helps.
- Say concretely what the resource is and why it is worth a student's time.
- Name the author's perspective when it shapes the content (for example, "takes existential risk seriously" or "a left-wing critique of corporate power").
- Warn about practical hurdles: length, jargon, paywall, density.
- No em-dashes. No hype words ("crucial", "groundbreaking", "must-read", "landscape", "delve").

## Rules

- Never set `top_pick: true` on your own. Nico picks those.
- Never remove an entry without asking. If a link is dead, look for a new URL (the author's own site, publisher, or an archived copy) and propose it.
- Keep each entry's `checked` date current when you verify it.
