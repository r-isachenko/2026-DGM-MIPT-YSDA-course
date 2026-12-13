# Course context and author decisions

Migrated 2026-09-05 from the project’s saved memory. Current sources and the author’s newer instructions take precedence over dated status notes.

## Durable author preferences

- Keep Outline slides strictly for the agenda. Never add notation, definitions, explanations, or other lecture content to them.
- `lectures/merged/` is managed by the author. Never run `merge_lectures.py`, rebuild, edit or sync that directory without an explicit request.
- An explicit request to commit is sufficient authorization within the requested scope; review the diff and commit without another confirmation. Keep commit and PR text free of agent attribution.
- Before every commit and push, determine all affected lectures from the current diff (including staged, unstaged and untracked sources) and, for a push, the outgoing commits. Compare each affected lecture's Recap with the previous lecture's body, and its body with the next lecture's Recap. Also check its Summary, repeated definitions/formulas/notation and Training/Sampling blocks, cross-lecture references, Outline and README Materials hierarchy, Slidev catalog and source/PDF freshness. Use the current approved format and recorded author decisions; Slidev is authoritative. Fix clear drift within the authorized scope, rerun the affected checks, and record the actual coverage and any unresolved editorial question. A build/source-check pass alone does not establish semantic agreement. Reuse still-valid evidence when sources and dependencies have not changed; documentation-only changes do not require rebuilding lectures. Requested by the author on 2026-09-27 after extensive edits to Lectures 3–7.
- When the author marks lecture preparation complete, publish that lecture's row in the root README Materials table, including a link to the fully revealed PDF. Move an existing row out of the comment instead of duplicating it; leave other unpublished lectures and seminars hidden.
- Topic moves follow the [shared transfer procedure](../.agents/skills/recap-sync/references/topic-transfer.md) before task completion, including dependent Recaps outside the named source/destination pair. This also applies when no commit is requested.
- Use the five project lecture-check skills in `.agents/skills/` and the PDF skill for artifact inspection.

## Known course state

- As recorded 2026-08-30, Lecture 14 was unfinished. Check its current status before treating it as authoritative or propagating its draft content into other lectures; expected draft recap/summary/README gaps are not urgent defects by themselves.
- The full consistency audit (groups 01–20 and 12 author decisions) finished 2026-09-02. The author deleted `audit-groups/`; do not recreate it or re-propose settled changes merely from old audit notes. Current lecture sources are the post-audit baseline. Examples: `\qagg` carries `\bphi`, transition noise is `\bepsilon_t`, annealed Langevin uses two-index `\bx_t^l`, the DSM duplicate frame in Lecture 6 is intentional.
- Course-refresh was closed by the author on 2026-10-24 in its accepted scope. The author will review discrete diffusion separately. Remaining refresh suggestions are not pending tasks: do not recreate the report, reopen its checklist, or expand lectures without a new request. The refresh report, historical Recap audit, and dedicated temporary QA artifacts were removed at the author's request; approved course content and shared editorial conventions remain authoritative.

## Slidev editorial decisions

- 2026-10-11: Slidev is the sole lecture source format. Keep one fully revealed `LectureN.pdf`, formerly the handout. Migration journals and maps are removed. See [AGENTS.md](../AGENTS.md) for shared style and editorial rules and the [Slidev README](../lectures/README.md) for commands.
- 2026-09-11: Keep Lecture 1’s histogram on its original single frame; replace only the image with an interactive histogram whose sample count is 10 / 100 / 1000 / 10000.
- The two-Gaussian KL demo is now used in Lecture 5; reuse notes remain in `lectures/deferred-demos.md`.
