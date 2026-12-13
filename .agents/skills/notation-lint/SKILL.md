---
name: notation-lint
description: Check course notation, citations, figures, reveal conventions, and Training/Sampling blocks in Slidev slides.md. Use for notation/style review or after substantive source edits; distinguish source checks from rendered typography checks.
---

# Notation lint

Read [shared context](../lecture-audit/references/formats.md)
first. Follow the [course conventions](../../../AGENTS.md#notation-and-sources).
Read `lectures/theme/setup/macros.json` at runtime instead of hardcoding the
macro inventory. Shared definitions themselves are not raw-notation violations.

## Common checks

- In lecture math, flag raw `\mathbf`, `\boldsymbol`, `\mathcal`, `\mathbb`,
  handwritten KL/JSD/FID/MMD, and inconsistent parameter/vector notation when a
  course macro is required. Verify that the suggested macro exists; if absent,
  propose an addition to the shared source. Do not mistake ordinary prose such as
  a paper title containing KL for an unexpanded math operator.
- Check source attribution for results, claims, and figures from papers. A title,
  agenda, or original explanatory slide is not missing a citation solely because
  it has text or a heading. Recap figures still need their original sources.
- Check local figure paths and existence; use the Slidev asset conventions.
- Existing Training/Sampling blocks keep canonical titles (optional algorithm name),
  ordered steps, imperative verbs, sentence punctuation, course loss/parameter
  notation, and whole-block reveals outside Recap. Recap slides are fully visible
  on entry, including Training/Sampling: no overlays or reveal directives; Slidev
  frontmatter uses `clicks: 0`. Check changed steps against the Training/Sampling
  and Recap rules in [AGENTS.md](../../../AGENTS.md).
  Do not invent a Training block absent from approved content.
- Classify a preserved source defect separately from a regression introduced by
  the current edit. Approved terminology and equivalent KaTeX adaptations are not errors.

## Slidev

Check `lectures/lectureN/slides.md` and relevant included sources/components:

- Reuse the shared theme and KaTeX macros. Check unique IDs and explicit click counts, meaningful Markdown/HTML boundaries, references in visible source blocks,
  local `/figs/...` and imported theme assets. Use `npm run check -- N` if the
  existing environment is available, and interpret its coverage accurately.
- Inspect math inside HTML for raw delimiters/commands; verify unsupported
  environments were adapted without changing the formula. Check shared macros with `npm run check -- N`.
- Inspect click groups and the initial state. Whole algorithms reveal together;
  future content stays hidden with reserved space. Do not split paired delimiters,
  fractions, or braces across separate math fragments. Look for empty clicks and
  unintended reflow; use browser evidence for actual visibility and geometry.
- Flag local font, scale, or symbol substitutions that conflict with the common
  course style. Verify recurring notation at equal scale in browser and PDF against
  the approved Lecture 1 when rendered checking is in scope. Matching macro names
  and an error-free KaTeX parse are insufficient evidence of matching typography.

## Report and authorized fixes

Give absolute path:line, rule, observed snippet, and concrete fix; include
slide/click or PDF page for rendered findings. Distinguish source-only coverage from
visual evidence. During a requested audit, report only. If a fix is
already authorized, apply the corresponding correction, including a necessary shared
macro, without a second approval request. Ask only when the intended mathematical
meaning or editorial direction is unresolved. Preserve unrelated formatting and
check affected recap/shared consumers when a correction changes their interface.
