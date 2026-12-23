# Codex implementation runbook

Use this file for an explicitly requested portfolio implementation run. Read the [implementation plan](portfolio-implementation-plan.md) in full. Carry out the work, verify it and leave the branch ready for review. This is a one-time task guide.

## Objective

A hardware hiring manager should see what John does, a defensible result and a direct route to a relevant case study without hunting through navigation. A design engineer should be able to follow the decisions and test evidence. A program manager should be able to identify ownership, constraints, dependencies and handoff. The site should work on desktop, mobile and keyboard alone.

Complete every feasible item in steps 1 through 6 of the plan, including the second set of examples when there is adequate evidence. The release procedure ends at a tested branch and a review summary. Do not publish.

## Start or resume safely

1. Confirm the repository is `johnleiga/johnleiga.github.io`. Read applicable repository instructions, the plan, all four HTML pages, the CSS, JavaScript, asset references, both furnace diagrams and the current resume. Record the starting commit and inspect the working tree, local commits and available remotes.
2. Work exclusively on the existing `test_codex` branch. Fetch if permitted. If a local checkout is missing, track the existing remote branch. Fast-forward a clean checkout only when safe. If the checkout contains unrelated edits, leave them intact and use an isolated worktree when possible. For a detached task workspace, verify the source matches the intended branch before editing. Never overwrite someone else's work or touch a different branch to get around a block.
3. Check for prior implementation commits or a local progress record. Recheck what actually works before repeating it. Preserve the expanded furnace page, case-sensitive diagram paths and ordered-list styling. Neither branch’s original resume is a reliable source for current employment.
4. Do not merge, rebase, force-push, reset, clean the checkout, change remotes, change Pages settings, open a pull request or deploy. Skip the plan’s integration and publication steps during this run. Keep release notes in the final report. Never use external upload, analytics or image-processing services for private material.
5. Record a baseline before visual changes. Serve locally on loopback, inspect the homepage and all detail pages, capture desktop and mobile screenshots if supported, and record file sizes and visible issues. Keep screenshots, logs, temporary tools and private source documents outside the published tree.

## Work continuously

Treat the plan as a queue. Start with the highest-impact unfinished work, then move to the next item without waiting for routine feedback. Do not hand back a plan, stop at a milestone, or ask the user to choose between reasonable design details.

Repeat this sequence for each coherent change.

1. Identify the user-visible outcome and its acceptance test.
2. Implement the smallest complete change across markup, styling, scripts and assets. Preserve existing URLs and working behavior. Use the current static architecture and available local tools. Avoid a framework migration or new runtime dependency.
3. Test the changed paths. Inspect the rendered result where possible. For failures, diagnose and correct the cause, then retest. If blocked, try a materially different safe approach. Skip only the dependent work and resume the remaining queue.
4. Inspect the diff and run `git diff --check`. Stage only intended files by name. Inspect the staged diff, including binary filenames and sizes. Commit working increments with descriptive messages. Keep the site navigable at every checkpoint.
5. Maintain a short local log under the worktree’s Git metadata directory using `git rev-parse --git-path portfolio-progress.md` when writable. Record the starting SHA, completed commits, tests, outstanding blockers, next action and artifact locations. Keep private notes out of Git. If unavailable, use the task’s scratch space. After a context reset, recover from the plan, commit history, current diff and log.
6. Push only if explicitly authorized by the launch prompt and the original remote matches this repository. For an authorized push, verify the remote branch tip is an ancestor of the tested commit and use a normal fast-forward push to `refs/heads/test_codex` only. Do not publish unrelated local commits. If the remote has diverged or credentials are unavailable, retain local commits and continue independent testing. Never solicit credentials, change access controls or bypass approvals.

## Execution sequence

### A. Correct facts and resume handling

- Apply the plan’s factual corrections everywhere, including visible metrics, captions, alt text, metadata and project summaries. Establish a single consistent statement of what was tested, what was estimated and what was deployed.
- Use a current general resume only if explicitly supplied for public use or already verified in a later implementation commit. Check the document visually and extract its text when possible. For the December flagship, expect one page, four roles, 15 experience bullets, Applied Aerospace & Defense as the current employer and Purina ending in July 2026. Verify the contact links and dates. Preserve the original PDF bytes at `assets/files/John_Leiga_Resume.pdf`. Stage only that destination. Never commit the private editable file.
- If the approved PDF is missing or clearly wrong, leave the old file untouched, temporarily replace prominent stale download links with working project and contact actions, and report the missing replacement and remaining direct URL. Do not create a guessed resume or a broken link. Continue all other work.
- Do not invent project scope, achieved savings, awards, ownership, test results, qualifications or customer commitments. Leave out unsupported details. Never publish proprietary hardware or operating data.

### B. Build the homepage and shared navigation

- Follow the plan’s section order. Retain the dark visual identity and restrained blue accents. Give the first screen a professional title, a concise statement of scope, a real outcome with its qualifier, and project and resume actions when available. Remove the full-height decorative opening and redundant copy.
- Use meaningful HTML, a single primary heading, static results with units, and obvious full-card links. Keep titles, decisions and outcomes visible at rest. Design for touch and keyboard first. Eliminate hover-only information.
- Update navigation and offsets across every page together. Preserve old fragment destinations and implement return-to-projects links. Make the mobile menu, skip link, focus behavior and reduced-motion mode work. Keep content accessible when JavaScript fails.

### C. Finish the case studies

- Give each page a readable narrative, clear ownership, a constraint, a decision, evidence and an honest boundary. Lead with conclusions. Use captions, full-size diagram access and concise alternative text. Remove boilerplate conclusions and repeated skills lists.
- **Transducer.** Explain the error source, simplified sensing architecture, manufacturability and choice of the two most difficult prototype ranges. Keep development tests distinct from environmental qualification. Replace the single-image slider and avoid the narrow text column.
- **Furnace.** Start from the improved working-branch version. Keep both useful diagrams. Verify equipment order, what the rotary valve does, where finished-product density is measured and how feedback changes the temperature setpoint. Preserve joint credit for startup automation. Keep only defensible site and project figures. If labels are misleading or sensitive, use a simplified conceptual diagram grounded in the verified process.
- **Independent engineering.** Use one concrete reproducibility example and one limitation. Keep it separate from featured hardware work. Do not invent a public repository, performance figures or experiment data.
- **Program and production examples.** Use only supplied, publishable details. Add standalone pages when each has a distinct decision, action and evidence. Otherwise deliver compact, factual experience entries. Use present tense for ongoing readiness. Never publish empty pages, placeholder links or made-up timelines.

### D. Optimize, test and iterate

- Follow the plan’s asset budgets. Remove the preloader, unused template code and redundant fonts. Remove script initialization together with its dependency. Preserve required attribution. Keep useful original technical artwork unless a verified replacement is available.
- Add a lightweight, repeatable local check for broken relative links, fragment IDs, missing images and filename case where practical. Avoid adding a build requirement to the deployed site.
- Serve the site locally. Test the home page and each linked case study at 1363 × 936, 1024 × 768, 390 × 844 and 360 × 800. Inspect screenshots for contrast, alignment, awkward wrapping, clipped labels, large empty regions and diagram readability. Check at 200% zoom. Fix defects and repeat.
- Test real interaction paths with available browser tools. Open each card from image, title and body. Navigate with Tab, Enter and Escape. Confirm visible focus, menu state, return links, back navigation, PDF behavior, touch targets and contact destinations without sending messages. Verify content with scripts disabled, external fonts unavailable and reduced motion enabled. Check console and local request errors.
- Run available performance checks under comparable conditions. Report cold-transfer measurements separately from source file sizes. If Lighthouse is available, compare three mobile runs by median. If unavailable, use browser network measurements or a local asset inventory and label the substitution. Never fabricate a score.
- Perform a second pass as a skeptical hiring manager. Check whether a visitor can explain John's work after seeing the first screen, and whether each claim is supported by a case study or experience entry. Simplify anything that makes the reader search for the decision or result. Re-run affected checks after edits.

## Completion and handoff

Finish when all feasible implementation and verification work is complete, or when no safe independent task remains. Do not run out the clock, repeatedly poll a missing service, or expand the scope to fill time. If a session limit approaches, preserve a working checkpoint and the exact next action.

Before stopping, inspect the complete diff against the starting SHA, verify the working branch and report uncommitted changes. Confirm no production branch or deployment action was taken. If a push was authorized, verify the remote SHA and report whether it matches the tested commit. Stop only the preview servers you started.

Return one concise report with:

- Branch, starting and final commits, local versus remote status and a link to the branch when available.
- Completed work organized by plan step, with any deliberately omitted claims or pages.
- Before-and-after measurements, test results and locations of review screenshots. Distinguish passed, failed and untested checks.
- Remaining decisions with the smallest specific action needed, including resume status.
- A recommendation on readiness for human review, any release blockers and the next command or action to continue an interrupted run.

A completed run leaves a reviewable implementation and honest verification record. Release remains a human decision.
