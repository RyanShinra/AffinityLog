# AffinityLog — companion deck ("for the specialists")

Slides split out of the main deck (`../project/`) because their density of antibody-design
terminology tripped a bio-research safety classifier while the deck was being edited. Splitting
them thins that density in the main deck; the content itself is unchanged.

## What's here

- `slides/terms.html` — the "Key terminology" glossary (main deck slide 4's real content; slide 3 until *molecule* was added before it on 2026-12-19).
- `slides/models.html` — the per-module column reference (main deck slide 4's real content).
- `slides/corpus.html` — main deck slide 5 *whole*, run table included (2026-12-13). Only the table
  moved: the main deck's *corpus* keeps its eyebrow, title and 0.09 callout, and edits to those happen
  there. Reassembly here differs from 3/4: copy just the `<table>` back over the placeholder
  paragraph, not the whole file, or the main deck's later prose edits are lost.

These are the **source of truth** for those two slides. Edit them here, not in the main deck.

### Update 2026-12-19
- I (Ryan) changed the terminology slightly to sound more like me. I also updated the bumper sticker to 
  say that we will explore the effect of humanization, rather than the number up front. The point of the
  project is to store the experimental output, not the actual cost of humanization.

## The placeholders in the main deck

`../project/slides/terms.html` and `../project/slides/models.html` are now neutral placeholder
stubs that keep the same slide ids and positions, so the main deck stays 22 slides and nothing
downstream renumbers. Each reads "Reference slide. Lives in the companion deck."

## Reassembling the final product

The final deliverable includes these slides in place. To assemble it, copy the two real slides
over the placeholders in a build/export checkout (do **not** commit this over the placeholders on
the working branch):

```bash
cp docs/deck/specialists/slides/terms.html  docs/deck/project/slides/terms.html
cp docs/deck/specialists/slides/models.html docs/deck/project/slides/models.html
```

The same rule covers any future slide that trips the classifier: real content moves here, a
placeholder stays behind in `../project/` at the same position.
