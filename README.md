# Teaching AI: Reading List

A curated collection of resources for understanding AI and its effects on society: people and groups to follow, books, podcasts, and videos.

**Read it as a website:** https://USERNAME.github.io/Teaching_AI_reference_repo/

Each entry has a short description, a level (intro, intermediate, advanced), and topic tags, so you can find what fits your question.

## Suggest a resource

Know something that belongs here, or found a broken link? [Open an issue](../../issues/new/choose). The form takes a minute.

## How this repository works

The content lives in plain data files, one per section:

| File | Section |
|---|---|
| `_data/people.yml` | People & groups |
| `_data/books.yml` | Books |
| `_data/podcasts.yml` | Podcasts |
| `_data/videos.yml` | Videos |

GitHub Pages builds the website from these files automatically. To add an entry, copy an existing one, change the fields, and save. See [CONTRIBUTING.md](CONTRIBUTING.md) for the details.

Two automatic checks run on GitHub:

- **Validate data** runs on every change. It flags missing fields, unknown tags, and duplicate links.
- **Check links** runs once a month. It opens an issue if any link is broken.

## Setup (one time)

1. Create a new repository on GitHub called `Teaching_AI_reference_repo` and upload these files (or push them with git).
2. In the repository, go to **Settings → Pages**. Under "Build and deployment", choose **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. Replace `USERNAME` with your GitHub user name in `_config.yml` and in this README.
4. After a minute or two, the site is live at the address above.
