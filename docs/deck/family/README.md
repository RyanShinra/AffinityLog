# The family edition

A 12-slide version of the deck for a technical but non-specialist audience, presented live with
the speaker talking. It drops the database internals and keeps four beats: the drug, the tool, the
finding, and how the work was done. Speaker notes are in each slide's `<aside>`.

Published as a private Artifact: <https://claude.ai/artifact/Br6wRuSc1hptvf4tKd6327>.
Same rule as the main deck: these files are the source of record, the page is a rendering.

## How it differs from the main deck

- **Shared stylesheet.** `project/deck.css` holds the palette as CSS variables at the top, the type
  scale and the card layouts, and every slide uses its classes. To change the look, change the
  variables. The main deck can't do this: its slides carry inline styles only.
- **Bigger type** (body 34px, lead and callout 40px), because it is read off a TV across a room.

## Images

`/_blob/` ids in the slides are assets of the family artifact, not of the main deck.

| slide | asset | source |
|---|---|---|
| picture | `b95397399114e05cd5bca5053e6e0160` | `renders/antibody-her2-family.png`, from `renders/antibody-her2-family.py` (a variant of the main deck's schematic: maroon HER2, a curved cell, no chain labels) |
| finding | `827a5dfed6a87b0b1bd906c1cfeedfbf` | `renders/single-cropped.png` |
| finding | `476603cdfceea628bda04a7149a29ec2` | `renders/pair-cropped.png` |
| finding | `fb19c904252e1d6c39c7c742e5ad3f87` | `renders/complex-cropped.png` |

The three crops are 1344×840 windows cut from `docs/deck/renders/final_*.png` (1800×1400), each
centered on its molecule. All three use the same window size, so the molecules keep their sizes
relative to each other: the lone heavy chain still looks small next to the complex.
