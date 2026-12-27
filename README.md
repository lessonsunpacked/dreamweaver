# Adobe Dreamweaver · Course Companion

[Read the companion](https://lessonsunpacked.github.io/dreamweaver/) · [Teaching alignment and release checks](PLAN.md)

An independent Lessons Unpacked companion to Jim Maivald’s *Adobe Dreamweaver Classroom in a Book* (2022 release). Use your copy of the book and its authorized lesson files. Select the cover to open Before You Begin. Choose a lesson in the sidebar or the mobile menu.

## Stable links

Append a fragment to https://lessonsunpacked.github.io/dreamweaver/ to link directly from a course site.

| Destination | Fragment |
|---|---|
| Welcome and setup | `#part0`, `#how-to`, `#part1`, `#materials`, `#downloads`, `#site` |
| Lesson guides | `#part2`, `#lesson1` through `#lesson12` |
| Practice and textbook alternatives | `#workspace-or-page`, `#extract`, `#accessibility`, `#media`, `#fonts`, `#interactive`, `#forms` |
| Portfolio | `#part4`, `#overview`, `#requirements`, `#proposal`, `#implementation`, `#launch`, `#checklist` |
| Lesson references | `#selectors`, `#city-style`, `#lesson-templates`, `#link-states` |
| Inline help | `#first-unpacked`, `#workspace`, `#github`, `#pages`, `#local-remote`, `#ai`, `#troubleshooting` |

Each phase contains its own evaluation rubric. The old #evaluation bookmark opens the portfolio overview.

## Maintenance

Edit [the three rubric CSVs](development/rubrics/) and rebuild. Each CSV supplies both the student table and the rating data for Canvas. Verify the imported preview before assigning.

Edit the text in [development](development/). Run `python3 development/build.py` with Python 3.10 or newer and commit the generated `docs/index.html` alongside the sources. The eleven inline guides come from reference.txt. The seven standalone Unpacked articles live in [docs/unpacked](docs/unpacked/) and load on demand. Preserve the compatibility redirect for old template bookmarks. Use the hosted version for illustrations, videos and interactive articles.

Do not commit student work, the publisher’s exercise files, credentials or private grade exports.

Copyright © 2026 Ethan Akarapunchai. All rights reserved. Third-party materials remain subject to their respective terms.
