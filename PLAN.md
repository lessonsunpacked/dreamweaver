# CIT 174 · Dreamweaver Course Companion

## Course Companion theme · Dark Magenta

Use the LU book layout. The primary color is a wine-toned dark magenta (`#460B3D`) inspired by the 2022 textbook cover. Use it for the cover background, section headings, underlined links and navigation. Set the cover title in white and use muted rose (`#E2A1CB`) for secondary details on the dark cover. Keep reading pages white. Mark the active lesson with bold dark magenta text and a matching rule on pale rose (`#F9EFF6`). Keep a visible keyboard focus outline.

Contrast ratios against dark magenta are 15.27:1 for white, 7.41:1 for muted rose and 13.60:1 for pale rose.

**Lessons Unpacked · Spring 2027 preparation · Classes begin January 18, 2027**

This plan tracks the work needed to teach beginners with *Adobe Dreamweaver Classroom in a Book (2022 release)*. Students use Pearson for guided practice, LU for corrections and original assignments, and Canvas for deadlines, submission and grades. The end product is a four-page professional portfolio built in three phases.

## Scope and ownership

- Use one LU repository, `lessonsunpacked/dreamweaver`. Keep editable materials in `development/` and publish approved student output from `docs/`. No instructor repository is planned.
- Keep original textbook downloads, PSD files, finished examples, grading imports, student work, private links and contact details out of Git history. A development folder in a public repository is public too. Retain LU copyright and permission language. Check rights before reusing illustrations.
- Use English, stable URLs, LU navigation, accessible HTML and printable instructions. Keep semester dates, instructor invitations, section policies and grades in Canvas. Link Canvas modules directly to each LU page.
- This is a work plan. An available source still needs review. Check a task only after verifying its output. Record the tested software version and review date with each compatibility update.

## 1 · Source inventory and first decisions

The supplied archive contains 11 Student Guides items, 11 Project items and 543 Lessons items. All 542 extracted lesson files matched the inner Pearson ZIP by relative path and CRC. Preserve one original archive privately. The lesson folders hold practice files. Collect the instructor's Canvas directions separately before deciding which instructions must be written.

| Priority | Existing source | Action and completion test |
|---|---|---|
| P0 | Canvas lessons 01–12 | Obtain a read-only export or copies. Record assigned sections, omissions, starter paths, required outputs and submission rules. Label each section reuse, revise or write. Flag discrepancies before replacing any directions. |
| P0 | Web Programming guides | Locate the four current originals and stable links. Compare them with the DW files. Record which source owns each shared explanation and check that students can open it without private access. |
| P0 | Portfolio requirements and grading | Resolve the decisions in section 4 before announcing Phase 1. Preserve three phases and current learning goals. |
| P1 | Pearson 2022 sample and student files | Use the sample for section references. Test exercises with legitimately obtained student files. Do not distribute those files through LU. |
| P1 | Project images | Exclude TP Outline, TP Query Blueprint to Recommendations and TP Concept Map. All three describe Sakila SQL work. Leave originals untouched. |

## 2 · Reuse and revise the student guides

**Shared material.** Review [Web Programming](https://lessonsunpacked.github.io/web-programming/) lessons [1-1](https://lessonsunpacked.github.io/web-programming/lesson-1-1.html), [1-2](https://lessonsunpacked.github.io/web-programming/lesson-1-2.html) and [1-3](https://lessonsunpacked.github.io/web-programming/lesson-1-3.html). The four shared resources already exist according to the course owner. Locate their exact files before editing. Changes to Web Programming remain on hold.

- [ ] **GitHub Desktop basics.** Reuse account, clone, pull, commit and push guidance where the controls match. Keep VS Code Source Control and Sync Changes out of the DW instructions. Show how to verify a pushed commit on GitHub.
- [ ] **Local vs. Remote.** Adapt Build Coding Workspace, Workspace Table and Infographic – Workspace into one DW guide. Map the private local root to Dreamweaver's Local Site Folder. Show Lessons, Project and the top-level Templates folder in the Files panel. Students pull, edit and save in Dreamweaver, commit and push in GitHub Desktop, then verify Lessons/test.html online. Use one example repo name throughout. Supply text equivalents for diagrams. Move the instructor invitation details to Canvas.
- [ ] **Publishing with GitHub Pages.** Reconcile the existing Web guide with Setup GitHub Pages as a Web Hosting and its infographic. Keep common steps editor-neutral. Cover new versus existing repositories, index.html at the publishing root, main and /(root), Visit site, updates, missing assets, case-sensitive paths and 404s. Test with a second push. Explain the difference between repository and live URLs. Put DW-specific file selection in Phase 2.
- [ ] **Documenting AI use.** Link to the shared APA guide after verifying the citation model and access. Use a web design example if needed. Keep assignment permissions in Canvas. Explain how to avoid disclosing private data in shared examples.

**Dreamweaver-specific material.**

- [ ] **Download Lesson Files.** Replace the mistyped peachit domain in both visible text and hyperlink. Validate the Adobe Press registration route, ISBN 978-0-13-762330-3, account access, extraction destination and support link. Explain the Lesson 2 placeholder. Keep publisher content out of the public portfolio.
- [ ] **S01 · Extract Panel Alternative.** Combine S01.pdf with Styling Specification Supplement. Preserve the Photoshop exercise. Map Pearson pp. 145, 153, 165, 169 and 173 to styles, text, typography, gradients and image export. Specify layer, target selector, output path and visual check. Confirm the exported logo name, relative CSS path, standard gradient syntax and font choices. Test the handoff to Lesson 7.
- [ ] **Templates across Lessons 7–12.** Retain the single top-level Templates folder. Explain the difference between the site root and a lesson folder. Identify the active .dwt, how to scope updates and how to check one child page plus an earlier lesson for unintended changes.
- [ ] **Web Fonts Update.** Retain Google Fonts and Source Sans 3. Reconcile the earlier source-sans-pro references in S01. Fix sans-serif, load the weights actually used, remove stale scripts and verify template propagation, inheritance and fallback in a browser.

## 3 · Lesson-by-lesson production queue

Each row is a review target. Start from Canvas and the textbook. Write only missing guidance. Each page needs an objective, prerequisites, exact starting folder, assigned reading, changes or skipped steps, expected files, a completion check and a Canvas submission reminder. Add an annotated example only where it resolves a real ambiguity.

| Lesson | Action | Student verification |
|---|---|---|
| 01 Workspace | Retain workspace setup. Update panel names and shortcuts. Add a short Help and authoring-tool comparison task. | Save a workspace, locate a feature in Help and compare Live View with a browser. |
| 02 HTML | Retain fundamentals. Explain the absence of supplied exercise files. Add a small semantic markup check if missing. | Identify page structure, nesting and the purpose of a heading. |
| 03 CSS | Retain box model, cascade, inheritance and specificity. Use a short conflicting-rule example. | Predict the winning rule and explain the observed result. |
| 04 Code | Prioritize Split View, comments, tags and error checks. Review preprocessor work for optional status. | Edit and validate a small change, then check the rendered result. |
| 05 Design | Connect purpose, audience, sitemap and wireframes to Phase 1. | Justify a design decision using evidence from the three sites reviewed. |
| 06 Layout | Insert S01 at each affected step. Check Photoshop access and the supplied mockup. | Compare typography, navigation, images and gradient to the mockup. |
| 07 Templates | Link the template guide. Check editable and locked regions and relative paths. | Update a shared element without overwriting unique content. |
| 08 Text and tables | Retain lists, table headers, captions and spell checking. | Correct a spelling error and verify a meaningful data table. |
| 09 Images | Review image paths, dimensions, descriptive alternatives and carousel behavior. | Test an image on two viewport sizes and explain its alternative text. |
| 10 Navigation | Cover relative, absolute, email and in-page links. Add keyboard focus and social links. | Test every destination and complete a keyboard-only navigation pass. |
| 11 Publishing | Preserve hosting concepts. Map optional FTP work to the chosen Pages workflow. Include maintenance. | Publish a change, check the live URL and describe recovery from a bad update. |
| 12 Mobile | Apply the fonts guide. Check the bundled Bootstrap version against the teaching environment. Verify preview alternatives. | Test narrow and wide layouts, navigation, font loading and overflow. |

## 4 · Term project and assessment corrections

Keep **Proposal → Implementation → Launch**. Establish one requirements page for Home, About, Showcase and Contact. Link it from the overview, all phases, checklist and student rubric summaries. Keep actual rubric CSV imports in Canvas staging.

- [ ] **Overview.** Preserve the professional portfolio. Distinguish the private coursework repository from the public portfolio. Specify which URL is graded, what may be public and how to use safe contact details. Never instruct students to publish their entire coursework repository.
- [ ] **Phase 1.** Retain three site analyses with evidence, synthesis, site plan and four low-fidelity wireframes. Align permitted Word/PDF formats with filename examples. Preview responsive behavior, keyboard access, labels and contrast before students plan layouts.
- [ ] **Phase 1 rubric.** Professionalism is labeled 10 but awards 20/15/10/0. Proposed correction is 10/7.5/5/0. Confirm 30 research + 35 plan + 25 wireframes + 10 professionalism = 100. Repair the split Showcase rating description and verify the No Evidence column after import.
- [ ] **Phase 2.** Require draft content, four linked pages, two external CSS files, at least three showcase entries with visuals, contact fields and visible commit progress. Align the checklist's two-image minimum with the per-entry rule. State when the two unordered and two ordered lists are due. Show exactly which files move from Project to the public site and how later changes are synchronized.
- [ ] **Form decision.** Resolve the visible form, functional form and email delivery conflict. Proposed baseline is labeled controls, input validation and an explanation of processing. Require actual delivery only if an approved service, safe test and matching rubric are provided. Explain static hosting limits.
- [ ] **Phase 3.** Treat Phase 2 as first publication and Phase 3 as verified final release. Replace repeated hosting directions with the shared guide. Fix the incomplete redesign sentence. List the current repository URL, live URL and completed checklist in Submission. Check the Canvas submission method accepts all three.
- [ ] **Final checklist and rubrics.** Retain the Where Implemented evidence column. Match criteria to instructions and examples, including mobile navigation, form behavior, headings and alt text. Replace private SharePoint links with LU links. Verify 100 points per phase in a test course. Publish only the student-facing criteria on LU.

## 5 · Write only the missing coverage

Search Canvas and the Web Programming resources first. Reuse explanations where possible. Write the DW exercise, expected result and troubleshooting note where coverage is absent. The placements below are proposed. Avoid adding a separate graded lab for each topic.

| Proposed resource | Placement | Minimum new material if missing |
|---|---|---|
| Forms and processing | Before Phase 2 | Build labeled controls, validate input and trace a sample request from browser to server. Distinguish GET and POST. |
| Multimedia and social presence | Lessons 9–10 | Add audio, captioned video, an additional embedded object and an accessible social link using approved sample content. No personal social account required. |
| Interactive components | Lessons 9 and 12 | Compare a UI framework with a web application framework. Configure one animated component, test keyboard use and provide reduced-motion behavior. |
| Accessibility review | Start in Lesson 2, repeat in Phase 3 | Provide a compact audit for structure, contrast, alternatives, captions, labels, focus and keyboard access. Record a defect, fix and retest. |
| Website maintenance | Lesson 11 and Phase 3 | Add a short exercise on hosting choices, deployment, broken links, routine updates and rollback. |
| Help and proofreading | Lessons 1 and 8 | Add inline tasks for finding a feature, explaining it and checking spelling. |

## 6 · Outcome coverage and evidence

Numbering follows the supplied CIT 174 outcomes. These are planned checks, not claims that existing materials already assess each skill.

| SLO | Where to teach | Evidence to verify |
|---|---|---|
| 01 Hosting steps | L11 | Sequence the steps from source files to a live URL. |
| 02 Project management | L05, P1 | Explain milestones, assets, review and handoff. |
| 03 Testing and maintenance | L11, P3 | Describe a test, publication and maintenance cycle. |
| 04 Authoring tools | L01 | Explain when visual editing helps and when code inspection helps. |
| 05 Workspace | L01 | Demonstrate a saved customized workspace. |
| 06 Templates | L07 | Show child pages inheriting an update. |
| 07 Saving a site | Setup, L01 | Save, reopen and locate a page under the correct site root. |
| 08 Spelling | L08 | Identify and correct a spelling issue with the tool. |
| 09 Help | L01 | Use Help to explain a feature and its limitations. |
| 10 Interpret CSS | L03 | Explain the winning declaration. |
| 11 Apply CSS | L03, L06, P2 | Demonstrate a working external style rule. |
| 12 Live View | L01 | Preview a saved page in Live View. |
| 13 Browser testing | L01, P3 | Compare local and published browser output. |
| 14 Images | L09, P2 | Arrange images without distortion. |
| 15 Links | L10 | Demonstrate multiple working link types. |
| 16 Social presence | L10 | Integrate a relevant social destination and verify its label. |
| 17 Tables | L08 | Structure related data with headers. |
| 18 Forms | Forms, P2 | Build and test labeled controls. |
| 19 Processing | Forms | Explain where submitted data goes and what handles it. |
| 20 Frameworks | L12 | Compare framework roles and examples. |
| 21 Animated widgets | L09, L12 | Operate and test an animated component. |
| 22 Audio and video | Media | Demonstrate both types and accessible alternatives. |
| 23 Other media | Media | Test an additional object and fallback. |
| 24 Publication | L11, P2 | Open the deployed site as a visitor. |
| 25 Mobile | L12, P3 | Check navigation, readability and overflow at narrow widths. |
| 26 Accessibility | L02–12, P3 | Explain a barrier, identify relevant guidance and verify a fix. |

**Lancer Critical Thinking.** Use the existing Phase 1 synthesis and Phase 3 testing. Ask students to connect evidence to a design choice and explain how a retest supports their conclusion.

## 7 · Delivery sequence and release checks

Proposed preparation windows in Central time. Resolve dependencies before advancing. A date is a planning target, not a student deadline.

| Target | Deliverable and acceptance check |
|---|---|
| Dec 25–31 | Inventory Canvas, confirm shared guide locations and settle the grading, form and repository decisions. Record outstanding sources explicitly. |
| Jan 1–5 | Prepare LU navigation, Before You Begin, workspace test, downloads, L01–05 and Phase 1. Test from a clean student account. |
| Jan 6–10 | Complete L06–12 revisions and run the full template sequence. Recheck paths, fonts, images, Bootstrap and publication after copying only approved portfolio files. |
| Jan 11–14 | Fill verified SLO gaps. Reconcile all three phases, rubric imports, examples and the downloadable checklist. |
| Jan 15–17 | Run release checks and verify Canvas links as a student before the January 18 start. Defer cosmetic enhancements if any required workflow fails. |

- [ ] Build only approved pages into docs. Use stable paths for setup, lessons, supplements, project and resources. Confirm cover, contents, previous/next navigation, mobile menu, print output and keyboard focus.
- [ ] Test installation guidance on macOS and Windows. Follow the workflow from a blank local folder through two published revisions. Check GitHub URLs and visitor access independently.
- [ ] Review public files for publisher assets, solutions, real student data, hidden metadata, instructor-only notes and private links. Check every download and external destination.
- [ ] Validate every required outcome against an actual task. Confirm all three rubric totals, the checklist upload and link submissions in Canvas Student View.
- [ ] After publication is authorized, enable Pages for the approved output, verify live pages and then link Canvas directly to each resource. Record the tested revision, unresolved issues and a rollback point. Repeat compatibility checks before the next term.
