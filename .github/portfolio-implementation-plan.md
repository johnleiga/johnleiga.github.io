# Engineering portfolio implementation plan

**Working branch** `test_codex` · **Release branch** `main` · **Status** Planned

A visitor should be able to identify John’s engineering discipline, see a defensible result and open a relevant case study from the first screen. The case studies should show how he made design decisions and how he moved hardware through builds, tests and handoff.

Keep the static GitHub Pages setup, dark palette, headshot and existing project URLs. Keep the site usable with plain HTML and CSS. Use small, reviewable commits on `test_codex`. Publishing is a separate decision.

## Starting point

| Snapshot | What matters |
| --- | --- |
| [Working branch at 760350a](https://github.com/johnleiga/johnleiga.github.io/tree/760350a88fc452a4198b9c05756894c23926f352) | Already contains the expanded furnace article, process flow, density feedback diagram and ordered-list styles. Preserve these changes. |
| [Deployed source at a270bb9](https://github.com/johnleiga/johnleiga.github.io/tree/a270bb9a6bacc75991fdb6633cb9cc2e15530cb1) | At review, the working branch was two commits ahead and four behind. The only changes specific to main were a different resume PDF and three Finder metadata files. Both PDFs are outdated. |
| Desktop review at 1363 × 936 | The portfolio section started 1,743 px down the page. Each card had a 34 × 34 px link. The title did not open the project, and keyboard focus left the overlay invisible. |
| File sizes | The homepage references about 7.9 MB of local assets before compression. The background and transducer thumbnail account for 6.83 MB together. These are file sizes, not measured download times. |

## Build order

Start with the four existing pages. Finish steps 1–4 before adding new case studies. Step 5 is independent of the first release. Run step 6 on every release candidate.

| Step | Deliverable | Effort estimate |
| --- | --- | --- |
| 1 | Current resume and consistent project claims | 1–2 hours |
| 2 | Homepage, navigation and accessible cards | 3–5 hours |
| 3 | Transducer, furnace and independent project pages | 4–7 hours |
| 4 | Smaller assets, simpler scripts and link previews | 2–4 hours |
| 5 | Additional program and production examples | 4–8 hours once public material is available |
| 6 | Verification and release review | 1–2 hours per pass |

The first release is roughly 11–20 hours of work. Estimates exclude waiting for source material and creating new engineering illustrations from scratch.

## 1. Correct the public record

**Files** [Resume PDF](../assets/files/John_Leiga_Resume.pdf), [homepage](../index.html), [transducer](../aerospace-pressure-transducer-redesign.html), [furnace](../industrial-furnace-system-optimization.html).

- [ ] Export the current approved general resume to the existing PDF path. Confirm the latest aerospace manufacturing role, correct employment dates, working contact links, selectable text and one-page fit. Keep editable sources and application-specific files out of this public repository.
- [ ] Remove claims that a program was preserved or won. Use the verified prototype outcome. Keep estimated system cost reduction (30%) separate from estimated mechanical component cost reduction (about 50%). Do not imply production release or realized savings.
- [ ] Credit the furnace startup sequence as a joint effort. Describe the estimated annual savings across both facilities once, with the estimate visible. Distinguish the 14-furnace process optimization from the two-site startup rollout.
- [ ] Keep capital project totals separate from any individual feed-system upgrade unless a project-level amount is documented. Apply the same rule to hardware contract value, cost estimates and savings.
- [ ] Check the actual diagrams, captions, image descriptions, page metadata, results section and resume against the same facts. Remove customer identifiers, restricted geometry and site-specific operating limits from public illustrations where disclosure is unconfirmed.

**Done when** the same result has the same scope, ownership and validation status wherever it appears. The existing resume URL opens the approved PDF. Unconfirmed figures are omitted.

## 2. Put the engineering work first

**Files** [index.html](../index.html), [main.css](../assets/css/main.css), [main.js](../assets/js/main.js) and the shared header markup in all project pages.

### Homepage sequence

| Position | Content and behavior |
| --- | --- |
| Introduction | One visible H1, John Leiga. Add “Mechanical Engineer · Hardware Technical Program Management” and one sentence about designing, testing and bringing hardware into production. Make **View projects** primary and **Resume PDF** secondary. |
| Selected results | Use static numbers with units and visible qualifiers. Link each to its supporting example. Start with estimated system cost reduction, furnace count and estimated annual savings. Add program scope only when its supporting example is ready. |
| Featured work | Lead with transducer design and furnace controls. Add program execution alongside them once it has its own case study. |
| Experience | A concise reverse-chronological timeline. Give each role one line on responsibility and a relevant example. Fold the useful About and Focus Areas material into this section. |
| Independent engineering | Present the quantitative system separately with a short explanation of its engineering value. |
| Contact | Direct email, LinkedIn, GitHub and resume links. Remove repeated personal philosophy and duplicate portraits. |

- [ ] Replace the full-viewport background with a compact introduction on the dark surface. Use a slim desktop navigation bar and a labeled mobile menu. Preserve the existing project filenames. Keep meaningful destinations for old fragments, especially `#portfolio`, `#resume`, `#about` and `#focus`.
- [ ] Make each project one semantic anchor containing its image, visible title, one decision and one outcome. Use hover for decoration only. Add a high-contrast focus ring and meaningful accessible names. Avoid nested links and duplicate tab stops.
- [ ] Use a real menu button with `aria-expanded` and `aria-controls`. Support Escape, restore focus on dismissal and keep links reachable without JavaScript. Add a skip link and accessible names for icon-only controls.
- [ ] Link every case study back to `index.html#portfolio`. Add a relevant next project and resume link at the end. Update or remove sidebar offsets and scroll tracking when replacing the sidebar.

**Done when** the role, project action and resume are visible at 390 × 844 without scrolling. At 1363 × 936 the first featured project title is also visible. Clicking an image, title or card body opens the same project in one action. Tab and Enter work with a clearly visible focus indicator.

## 3. Make each case study answer a different question

Use a short opening with the constraint, personal responsibility and verified result. Follow with the decision, supporting figure, test evidence and limits. Give the narrative a readable column around 65–75 characters wide. Use a wider row for diagrams. Provide captions and a full-size link for technical figures.

### [Pressure transducer](../aerospace-pressure-transducer-redesign.html) — Why change the design?

- [ ] Move the narrative out of the narrow summary column. Replace the single-slide carousel with a static, labeled before-and-after figure. Explain which compensation hardware was eliminated and why the change worked.
- [ ] Explain how changes in sensor gap drove the redesign and how the change affected assembly and calibration. Keep the illustration conceptual.
- [ ] Show the validation decision in a short table with test selection, acceptance criterion and observed result. Explain why the two most difficult diaphragm ranges were tested first. Keep broader product qualification testing separate from this prototype result.

### [Furnace controls](../industrial-furnace-system-optimization.html) — How did the change reach production?

- [ ] Retain the branch’s [process diagram](../assets/img/portfolio/perlite_process_flow.png) and [feedback diagram](../assets/img/portfolio/BD_Feedback.png) as source material. Verify material direction, baghouse separation, rotary valve sealing, screening and diverter routing.
- [ ] Distinguish incoming ore feed from the finished-product density measurement. Check the feedback arrows and filtering terminology. Show the temperature setpoint adjustment and what disables automatic control. Confirm all displayed values are suitable for publication.
- [ ] Lead with the single-furnace trial, rollout decision and operator handoff. Explain why changing feed helped stabilize interacting control loops. Keep the startup sequence, airlock diagnosis and density control distinct. Shorten repeated lists and keep deeper DOE detail available below the summary.

### [Quantitative research](../quantitative-research-modeling-system.html) — How can a result be reproduced?

- [ ] Walk through one run from inputs to evaluation. Show a sanitized example of configuration, time-ordered validation, saved outputs and what would invalidate a comparison. Explain one limitation.
- [ ] Replace repeated descriptions of modularity with one readable architecture figure and an example artifact. Label the GitHub profile link accurately. Link to code only if the corresponding project is public.

**Done when** a reader can identify what John personally decided, how it was tested and what remains unverified within the opening summary and first figure of each page.

## 4. Reduce loading and interaction costs

- [ ] Drop the 5.75 MB sand image from the initial request. If a background remains, use responsive sizes under 250 KB. Replace the 3,024 px transducer thumbnail with responsive variants, targeting under 100 KB for the common card size. Set explicit dimensions and lazy-load images below the fold.
- [ ] Test the [existing architecture SVG](../assets/img/system_architecture_diagram.svg) without external fonts or styles. Use a self-contained version if labels render correctly. Otherwise provide a legible compressed preview and full-size original. Apply the same preview pattern to furnace diagrams.
- [ ] Remove the preloader element, styles and load handler together. Keep content visible before scripts run. Honor reduced-motion preferences.
- [ ] Remove counter and slider initialization as their markup is replaced. Audit Typed, Waypoints, Isotope, imagesLoaded, GLightbox, AOS and form validation across all pages. Remove unused script tags, CSS and corresponding calls in the same commit. Keep Bootstrap layout styles where used.
- [ ] Limit fonts to the families and weights actually displayed. Add unique page titles, descriptions, canonical URLs and Open Graph previews. Check the favicon and social preview on a shared link.
- [ ] Remove unused template assets only after checking references. Preserve required template attribution. Ignore `.DS_Store` and remove tracked copies during branch reconciliation.

**Targets** Under 1 MB total initial homepage transfer and under 100 KB transferred JavaScript on a cold mobile load. Record network totals including fonts with cache disabled. Check that first-screen text remains visible with scripts or external fonts blocked.

## 5. Add program ownership evidence

Build each page only when there is a specific decision and a defensible outcome. Avoid placeholder cards.

- [ ] **Aerospace program execution** · Proposed file `aerospace-program-execution.html`. Follow one sanitized customer requirement through deliverables, review, prototype scheduling, qualification and manufacturing readiness. Show a real dependency, who made the decision and what changed. Use a conceptual milestone diagram. Keep this distinct from the transducer design story.
- [ ] **Flight control production readiness** · Proposed file `flight-control-production-readiness.html`. Explain a material or assembly constraint, the BOM review, supplier coordination and how readiness is checked. Mark ongoing work accurately. Use a generic example with no customer drawings, part numbers or supplier data.
- [ ] If a standalone story would repeat the resume or require sensitive details, keep a short experience entry instead. Link approved new work from the homepage and relevant existing case studies.

## 6. Verify and prepare release

From the repository root, preview the working branch with `python3 -m http.server 8000 --bind 127.0.0.1`. Compare the same viewports before and after. Record results in the review, including any exceptions.

| Check | Pass condition |
| --- | --- |
| Desktop, tablet and mobile | Inspect 1363 × 936, 1024 × 768, 390 × 844 and 360 × 800. No clipped text, accidental horizontal scrolling or overlapping controls at 200% zoom. |
| Keyboard and touch | Tab order follows reading order. Project links, menu and return links work without hover. Touch targets are at least 44 × 44 CSS pixels. |
| Links and files | Every internal destination, fragment, contact link and PDF resolves. Check filename case, especially `BD_Feedback.png`. The PDF and website agree. |
| Resilience | No uncaught console errors, missing local assets or blocking overlay. Text, diagrams and navigation remain usable without animation or JavaScript. |
| Performance | Record median results from three comparable mobile Lighthouse runs, plus initial transfer, largest contentful paint and layout shift. Investigate regressions before release. |
| Content review | Check public wording, attribution, estimate labels and diagram legibility. Review the resume independently of the site. |

### Branch and release procedure

1. Keep changes on `test_codex`. Refresh the comparison with `main` before integration. Check for new changes beyond the baseline above.
2. Reconcile `main` into the working branch before publishing. Preserve the improved furnace article, its two diagrams and the ordered-list CSS. Resolve the binary resume path with the approved current PDF. Do not blindly select either branch’s original copy.
3. Review the final diff and rerun the checks after reconciliation. Prepare a pull request with desktop and mobile screenshots, transfer sizes, link results and any deferred work. Keep release separate from implementation.
4. After release approval, verify the Pages build, homepage, direct project URLs, resume and browser back navigation on the live site. If a release breaks access or exposes incorrect content, revert the release commit and verify the previous deployment.
