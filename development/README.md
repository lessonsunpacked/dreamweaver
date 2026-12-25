# Companion source

Edit the five text files in the order listed in `build.py`. Separate entries with `---` on its own line. Keep each first-line identifier stable for deep links. Titles and section order live in `contents.py`.

Run `python3 development/build.py` from the repository root with Python 3.10 or later. To regenerate both formats, install Playwright and Chromium in your development environment, then run `python3 development/build.py --pdf`. The optional CHROMIUM environment variable selects an existing executable.

Check page 2 links, phone navigation, and any reported overflow before committing both files in docs. See [the plan](../PLAN.md) for the remaining content review.
