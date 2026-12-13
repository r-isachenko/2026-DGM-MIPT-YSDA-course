# Codex — DGM MIPT & YSDA 2026

Before editing, read [the author's later decisions](.codex/project-context.md).
Current user instructions take precedence.

## Learning from slide edits

Use [the author's slide style](#authors-slide-style) when drafting
slides, proposing revisions or acting on critique. During an iteration,
apply the author's latest correction to the slide at hand. When the author
states a general preference, or the same reason explains corrections across
slides, update the relevant principle in this `AGENTS.md` as part of that task.
Use the author's feedback and accepted revisions as evidence.
Read the surrounding principles together and merge or replace overlapping
wording. A single local choice of size, color or detail stays with its slide
unless the author gives it wider scope.

If two directions appear to conflict, check which slide role, audience
prerequisite or presentation state each serves. If both apply in the same
situation and imply different edits, tell the author what each would mean
for that slide and ask which should guide future work. Revise the shared
principle once that choice is clear. Briefly mention any change to
the style guide when reporting the slide edit.

## Working on the course

- Slidev is the editable lecture format. The authoritative sources are
  `lectures/lectureN/slides.md`. See the [Slidev README](lectures/README.md)
  for commands and artifact paths.
- Use the [fast Slidev preview](#validation-and-presentation) after
  every lecture edit. Reserve the full build for affected lectures before a
  commit or push.
- Use `.agents/skills/lecture-audit` for a full audit and the notation-lint,
  recap-sync, summary-sync and readme-sync skills for focused checks.
  Read the selected skill and shared context before checking.
- Follow the [Summary and Recap rules](#summary-and-recap). When
  [moving topics](#moving-topics-between-lectures), use recap-sync and
  its transfer procedure for all dependent lectures, including those outside
  the named pair. Preserve source-only or report-only limits.
- Use the PDF skill for reading/rendering course PDFs, generated through the
  existing Slidev sources and commands.
- Do not touch, rebuild or sync `lectures/merged/` unless explicitly requested.
- An explicit commit request authorizes that commit. Review the diff first;
  do not add agent attribution to commits or PR descriptions.
- Before every commit and push follow `.codex/project-context.md`: check affected
  lectures and dependent Recaps, Summary, repeated formulas and Training/Sampling,
  Outline/README and source/PDF freshness, including outgoing committed changes.
  A successful build does not establish semantic consistency.
- Keep lecture content in English; Russian is welcome in chat and internal notes.
- Audits are report-only; an explicit request to apply a fix authorizes that fix.
  Ask only about unresolved editorial choices or missing facts.

## Sources and artifacts

- Each lecture has `lectures/lectureN/slides.md`, local `public/figs/`,
  optional demo components/lib, and one fully revealed `LectureN.pdf`.
- Each slide declares a unique semantic `id` and integer `clicks >= 0`.
  Outline transition slides also declare `section`. Keep IDs stable for browser QA.
- Share dependencies, `theme: ../theme`, and the approved Lecture 1 headmatter.
- `theme/setup/macros.json` is the editable source of truth for math notation.
  Shared taxonomy SVGs live in `theme/assets/`.
- PDFs are generated: fix Markdown, components or theme, then export.
  Do not patch PDFs manually. Do not touch `lectures/merged/` without a direct request.

## Notation and sources

Use shared macros rather than raw `\mathbf`, `\boldsymbol`, `\mathcal`, `\mathbb`
or handwritten `D_{KL}`. Search current lectures before adding new notation.
Examples: `\bx`, `\bz`, `\btheta`, `\bepsilon`, `\cN`, `\bbE`, `\KL`, `\pt`, `\qagg`.
Add missing macros to `theme/setup/macros.json`, never local lecture definitions.
Keep parameters, indices, conditioning and operators consistent across lectures.
Reuse familiar symbols throughout a derivation. Introduce a new letter only
when it helps the audience distinguish quantities that appear together.
Use lowercase letters for random variables, including scalar processes such as
$x_t$ and Wiener noise $w_t$. Use the shared lowercase bold macros for random vectors.
Write a Gaussian with two arguments, its mean and covariance, as
`\cN(\bmu,\bSigma)` or `\cN(\mu,\sigma^2)` in one dimension. For a density,
show the evaluation point on the left, as in `p_t(x)=\cN(a,t^2)`.

Every paper-derived result, figure or claim needs a visible `.source` block.
Link to the paper as a whole, preferably `https://arxiv.org/abs/<id>`.
Use only authors, short title and year in the link text, as in
`Ho J. et al. Denoising Diffusion Probabilistic Models, 2020`. Reuse the same
citation for the same work throughout the course, including Recaps. Separate
citations with ` · ` on one line or put them on separate lines.
Omit section, chapter, appendix, page, theorem, equation, algorithm, figure
and table references from both the footnote and its links. Keep such details
in speaker notes or figure provenance when useful. Keep image credits and
license links separate from the paper citation.

Local illustrations use `/figs/...`. Theme components import shared assets.
Record new image provenance and hashes in `public/figs/sources.json`.
Resources and fonts must work without network access.

## Author's slide style

- **Build on what the audience already knows.** Introduce a method through
  the problem it solves. Return to that problem when the result answers it.
  Title slides with the central concept, method or result. Reserve question
  titles for rare cases where students can already pose the question and
  answering it is the entire point of the slide. Put questions that motivate
  a method or connect two slides in the body or speaker notes. When an
  unfamiliar model serves as an example, introduce it through a problem
  students know.
  When continuing a derivation, start from the equation in the form students
  actually saw and show the change of form. Describe each step using terms
  already defined for the audience. In a plan, name what will be chosen,
  constructed or derived. Use the same step names in the derivation and
  introduce each specific choice or result at its step. Once an algorithm
  is out of view, refer to a step by naming the operation and the quantities
  it affects. Omit the step number. Use examples
  sparingly and choose ones students can follow with the tools introduced
  so far. Once an example makes the point, return to the general argument.
  Revisit it when it clarifies a new step. When proposing or
  reviewing a new slide, identify what leads into it, the step it contributes
  and what follows. Check the neighbors across Outline transitions too.
  When moving a topic earlier, rewrite its formulas, algorithm steps and
  figure labels using the notation and methods students have seen by then.
- **Make the reasoning readable aloud.** Keep the precise statement and its
  assumptions visible. Group equations by mathematical operation and explain
  the step a student would otherwise have to guess. When a question,
  conclusion or figure depends on a formula, show the formula first and
  keep it in view while referring to it. When a list answers
  the question, reveal the whole list on the next click. Leave further
  commentary to the lecturer.
  For a comparison, put the two expressions or diagrams in view together
  when possible. Align corresponding terms, identify what stays the same,
  and say what the difference means in practice.
- **Give the audience a clear place to look.** Center standalone equations
  in their available space. Keep related expressions together and leave
  breathing room between stages of the argument. Give the main figure room
  at projection size. When a diagram recurs, preserve its scale so changes
  are easy to see. Use the established blocks and colors to signal each
  element's role. Match highlighted symbols to the quantities in the plot
  and place the labels or formula needed to read it nearby.
- **Make a demonstration answer a specific question.** Choose an initial
  state that already shows the comparison. Each control should change a
  quantity students can identify, with the relevant reference held fixed.
  Check that the visible behavior agrees with the mathematics. For example,
  animating a parallel computation one item at a time can teach the wrong
  dependency. Use a static figure when it already shows the whole point.
- **Give each idea the space it earns.** In a revision, preserve the parts
  of the existing explanation that already work. Check each content slide
  at presentation size with all reveals visible. If more than half its working area is empty,
  rework the slide by combining related steps, giving a figure enough room
  to read, or working through a concrete example. If adjacent slides lead
  to the same takeaway, combine them around the formula or figure that makes it clear.
  When combining consecutive steps of a proof on one slide, keep the original
  equations, wording and order. If compression hides a necessary step, use the next slide and carry the
  starting equation or diagram across. A variant that adds one observation
  can often fit beside the method it qualifies. In a Recap, select the exact
  results students need to recall. Build the Summary around the lecture's main
  ideas and the steps that connect them. Use formulas or examples to make those
  steps concrete. In a course overview, name each major method and show
  how its central idea leads to a recognizable result. When different
  approaches lead to similar methods, show the shared prediction or
  equation and what changes between them. Place special cases beside
  the general method they illustrate. Return to the original modeling
  problem at the end and close with one idea students can carry across
  the course.

## Course structure and terminology

- Lecture content is English. Refer to earlier concepts by topic, not lecture number.
- Place a topic where its prerequisites are available and its result will be used.
- Place the full Outline immediately after the Recap, before any setup slides.
  Keep Outline slides to the high-level agenda with the current section or
  subsection highlighted. A short agenda can leave most of the slide open.
- Root `README.md` is the schedule: Materials bullets mirror ordered sections and
  subsections. Update it with section changes, preserving dates and publication
  comment wrappers. The Slidev README is the source/PDF catalog.
- Terms: Sampling (initially Sampling (generation)), Density evaluation for a ready
  model, Density estimation for learning, Model quality evaluation for assessment.

## Moving topics between lectures

A requested topic move includes the necessary dependent Recap, Summary, Outline
and README edits unless the user limits the scope. Apply the
[topic-transfer procedure](.agents/skills/recap-sync/references/topic-transfer.md)
to the affected sources in the same edit. Track where each removed recap item
went and verify coverage of its statements, assumptions and formulas. Follow
the [validation schedule](#validation-and-presentation) for preview and PDF export.

## Shared visual style and reveals

- All lectures strictly share approved Slidev Lecture 1: 16:9, 1280 x 720, fonts,
  sizes, spacing, blocks, notation and semantic colors. New content does not
  authorize a new style. Preserve unrelated formatting.
- Fix overflow with layout, line breaks or splitting slides; do not shrink fonts
  or scale content ad hoc. Leave space above actual multiline source footnotes.
- Compare recurring notation at equal scale in browser and PDF with Lecture 1
  and relevant earlier lectures. Fix theme/KaTeX/font causes rather than local hacks.
- Body explanations reveal progressively; future material stays hidden with its
  space reserved. Explicit click groups must have no empty steps. Verify forward,
  backward and return navigation. Do not split fractions, roots, paired delimiters
  or underbraces across independent math fragments.
- The sole PDF shows each slide fully revealed. Preserve meaningful static states
  in interactive demos and any content replaced during browser reveals.

## Training / Sampling

Use canonical block titles `Training` and `Sampling`, with optional algorithm
names in parentheses, not Procedure/Inference or model names. Use ordered steps,
even for two items. Each step uses an imperative verb and final period: Sample,
Compute, Solve, Update, Denoise, Reparametrize, Predict, Initialize, Return.
When a Training step has a displayed formula, use the list to name the action
and specify any choices the formula leaves implicit.
Separate independent samples with a comma. Use `\cL` for batch loss and `\btheta`
(or `\bphi, \btheta`) for parameters; preserve full ELBO and DDPM simple-loss names.
Reveal each algorithm as a whole block, with a pause between Training and Sampling.
Recap is the exception: all blocks and formulas are visible immediately.

## Summary and Recap

The final Summary synthesizes the lecture, normally in 5–7 bullets or fewer when
sufficient. After substantive changes, review all bullets together: consolidate,
replace or remove stale takeaways rather than continually appending new ones.
Typos alone do not require a Summary rewrite.

Each lecture after the first opens with a Recap assembled from the previous
lecture’s main blocks, statements and formulas. Copy the selected material
verbatim, including the assumptions needed to use each result, its notation
and its source citations. Shorten by omitting intermediate derivations,
explanations and secondary details. Any accompanying text must also come
from the previous lecture. After substantive changes, check both incoming
and outgoing Recaps for coverage of the main results and fidelity of each excerpt.

Every Recap uses `clicks: 0`, with no reveal directives or click-dependent visibility.
Prefer adding a missing result to an existing slide on the same topic. Add a slide
only when space or topic coherence requires it. Do not shrink fonts, compress
formulas or broadly reorganize Recaps to meet a numeric cap; there is no such cap.
Refer unresolved choices of emphasis to the author.

## Validation and presentation

Use the fast Slidev preview for every lecture edit, including a single wording
fix. Reuse the lecture’s dev server or start it from `lectures/` with
`npm run dev -- N`. After Slidev compiles the change, inspect the affected
slides in context and check the relevant click states. For a shared theme,
component or macro edit, preview representative slides in each affected lecture.
Run `npm run check -- N` for changes to slide metadata, sections, asset
references or shared macros. Run the relevant demo tests when demo logic changes.

Run the full build only before committing or pushing lecture changes. Validate
the accumulated edits for each affected lecture, including outgoing commits
before a push. `npm run finalize -- N` runs the source check, demo tests, web
build and fully revealed PDF export. Review every PDF page, dense pages at
full size, and the affected browser states. Apply the semantic and artifact
checks in `.codex/project-context.md`. Reuse a completed stage when its inputs
and artifacts match the revision being committed or pushed. If the author
explicitly requests a PDF during editing, run `npm run export -- N` and
inspect the edited pages. Follow the [Slidev README](lectures/README.md) for
server handling and build/export order.

Report a preview, check or build failure when it occurs. Identify the lecture
and the failing slide or command, and resolve it before completing that step.

Keep the shared pen panel and room for annotations. Drawings belong to logical
slides and preserve coordinates through reveals/navigation; exclude them from PDFs.
Save and verify annotation downloads before clearing/closing; there is no automatic
disk save. Verify actual pen, palm rejection, projector and tablet connection before
class and after relevant changes. Browser QA does not prove physical-device behavior.
Use localhost by default. Demo randomness must be reproducible, with clear initial
state/reset; test mouse, keyboard, pen and return behavior. Do not assume presenter
and viewer synchronization without checking.
