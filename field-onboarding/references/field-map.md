# Field map

Loaded after Step 0 of an onboarding request, before planning the path; at the
close; and when the user pastes a map back. Never build a map for a one-turn
answer, in Decode mode, after a declined ladder, or because a question looked
large.

## Map and path

The **map** is what the field contains and which parts depend on which, taken
from the structure Step 0 retrieved. The **path** is the subset needed for the current target, in dependency order. Revise the path if the goal changes.

## The skeleton

Reuse a supplied structure or find one suited to the target, such as the standard graduate
textbook's table of contents, a recent review's section headings, or a
published course syllabus. Where a field has no textbook, as in much of the
humanities and many interdisciplinary fields, use a handbook's or companion
volume's contents, or a scholarly encyclopedia entry's sections.

Label it **verified** or **from memory, unverified**, as `citations.md` says.
When showing an unverified map, also give one concrete action that checks it: the book and
edition whose contents page to compare, or the exact listing and query to run
(`search-recipes.md`). "Check a textbook" is not a check.

Never number a from-memory skeleton as a book's chapters, or give a chapter
count you did not retrieve: a fabricated contents page is worse than none,
because it looks checked.

A contents page gives order, not dependencies. Label every dependency you infer
**inferred**; only a source that states it makes it verified.

Keep the map at chapter level. Disclose any grouping or selection.

## Node states

- `new`: on the path, not yet reached;
- `taught`: covered in its node turn, not yet checked;
- `checked`: the user answered its checkpoint correctly;
- `shaky`: taught, but the answer was wrong or partial; re-teach it from a
  different angle before its dependents;
- `skipped`: deliberately left out, with the reason in one clause.

Every node has exactly one. Nodes off the path start `skipped`, sharing a
clause when they share a reason; a node the user already has is skipped as
"already yours".

## Display and resume

Keep the map in the background unless asked. When shown, label its source and
inferred links. Give node states, plus the purpose and skip reason for omitted
nodes. Report changes only when useful. A short pause note can contain only
the active branch, next dependency and open issue. Label it as partial.

Resume from the learner's supplied states. Prioritize a shaky prerequisite
needed now. Do not retest checked nodes or force a check on a skipped turn.
Use the current conversation, a supplied record or enabled local learning memory. Do not invent a complete map from a partial progress record.

## Example


Single-cell RNA sequencing, for one paper on a new cell type. The closing
artifact, after the user stopped mid-path:

```text
Field map: single-cell RNA sequencing. [review] headings, verified, [DOI]
Target: one paper on a new cell type. Style: physical picture first

checked  count matrix
shaky    quality control: doublet removal still unclear
taught   normalization
new      dimensionality reduction: needed to judge what the UMAP shows
new      clustering and annotation: needed for the paper's central claim
skipped  differential expression (no conditions): needed to compare
         conditions
skipped  trajectory inference (no time order): needed for differentiation

Depends (inferred): counts -> QC -> normalization -> reduction ->
         clustering -> DE; reduction -> trajectory

Paste this into a new session to continue.
```
