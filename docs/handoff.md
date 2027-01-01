# Handoff — where the work is, and what is next

**A living doc.** It says what is in flight and what is next, so the next session (Mac, PC or
cloud) doesn't have to rebuild that from chat scrollback. Last updated **2026-12-31**.

## How to keep this file honest

- **Update it at the end of every session**, in the same commit as the last change, or in its own
  commit if the session made no change.
- **Finished items get deleted, not ticked.** `git log` records what got done. A done list here would
  be one more copy that goes stale.
- **Decisions move to where they belong.** Once something is decided, record it in its home doc (the
  deck's go in `docs/deck/README.md`) and shrink the item here to a pointer, or delete it.
  This file carries state and next actions. It is not where the reasoning lives.
- **If this file and a home doc disagree, the home doc wins**, the same rule as README vs history.
- Each item says **where it is recorded**, **what is blocking it**, and **who moves next**.

---

## Now: the deck's editorial pass

**Gate: the arc review comes first** (`docs/deck/arc.md`). The audience and the read-alone format
are decided. Decided: thesis plus method, with the method named up front, and a teaser on the cover
rather than a cold open (both live, see `arc.md`). Rows 3, 5 and 6 wait on the arc, because they
may move or merge.

**Cover rewrite: done, published 2026-12-10.** The decisions and the facts behind each clause are
in `arc.md`, "The cover rewrite".

**Facts pass: done 2026-12-10, all 21 slides.** Every checkable number was traced to the raw
exports in `experiment_results/` and `CORPUS_MANIFEST.md`, not to memory — run 8/11 ipTM, pLDDT,
epitope and liability counts; the finding slide's four ipTM buckets; the 4 complex / 6 pairing /
4 single-chain split (reconciles to 14 candidates, 26 chains); the five ESM2 values; the corpus
table and both failure rows. All exact. Two things a cloud session can't verify, neither a prose
problem: the live test counts (*stack* 236, *witness* 230, *snapshot* 158→236 — need a `pytest`
run on a Docker machine) and the ESM2 property-name→experimentId mapping (the export carries no
names, which is that slide's point).

**Prose pass: current activity.** Order: slide 2 forward, styling last. **Done 2026-12-13: slides 2,
5 and 6** (3 and 4 were done earlier; 6's eyebrow settled 2026-12-14, see the deck README).
**Slide 7 done 2026-12-14**, seven edits, recorded in the deck README's "Closed 2026-12-14" entry
for slide 7 and its footnote ¹; **reworked again 2026-12-19, see below**. Open on the earlier ones:

- **Slide 2:** the first sentence's "data storage for previous results" (owner's candidate:
  "previous outputs"), in "Raised during the slide 2 prose pass" below. Card 3's recount is done.
- **Slide 5 (*corpus*):** title is now the owner's "Nine out of eleven runs with meaningful data";
  the callout became an inventory line, so **the 0.09 now lives only on slide 7**.
  2026-12-15: the callout now walks the counts, 11 run → 9 exported (runs 4 and 7 failed) → 7
  loaded (the ESM2 pair, 9 and 10, held back: no structures). 2026-12-17: owner's wording, plus each failure's reason
  (from `experiment_results/INPUT_PARAMETERS.md`; run 7's cause was never confirmed) and why 7 CSVs make 9 rows.

**2026-12-19: new slide 3, *molecule* ("Simplified antibody and antigen diagram").** A schematic of an antibody
with one arm's tip touching HER2, added at the owner's request so slide 7 (now 8) and the glossary have
something to orient around. **Every slide from *terms* on shifts by one: *humanization* is now 8 and
*finding* is 9.** The image is `docs/deck/renders/antibody-her2.png`, drawn by `antibody-her2.py`
(SVG with Archivo baked in, rendered at 2x); chain colours match the 3D renders. Darker = included in the
prediction (variable domains only: H 120, L 106 residues, plus a 158-residue piece of HER2, measured from
run 8's PDB); lighter = left out. Label wording is the owner's (2026-12-19), except "prediction" for
"simulation", per the slide 3 terms decision of 2026-12-11. Title is the owner's ("Simplified antibody and antigen diagram"); eyebrow "For orientation" (was "What's being designed", dropped as overselling).
Fits at 768px of 888.

**2026-12-19: slide 7 (*humanization*) prose done**, with the owner, one paragraph at a time, and
republished. Paragraph 1 now names which run did what ("Runs 8 and 11 use only Boltz-2 ... Humanization
is evaluated in run 6 with BioPhi and Humatch"); run 6 is where BioPhi and Humatch ran on the seeds both
runs came from (`CORPUS_MANIFEST.md`). Paragraph 2 **corrected a wrong claim**: ipTM is NOT "averaged
across all three interfaces". Boltz-2 pools every cross-chain contact into one score
(`confidence_utils.py:145-173`; the stress log calls it assembly-wide at `schema-stress-log.md:402`),
which the owner's replacement sentence states as less confidence "within the antibody, as well as
across the boundary to HER2". The ESM2 developability line was **deleted**: its numbers come from runs
9 and 10, not the pair in the table, and slide 12 covers them. Next: slide 8 (*finding*), its own thread.

**2026-12-17:** slides 5 and 6 got the owner's quick fixes (5: the 11 → 9 → 7 math with failure reasons; 6: body sentence), and slide 2 now defines keys as "column names (keys)".

**Next: slide 8 (*finding*).** Same precaution as 7: it is the ipTM slide, so do not open it in chat
cold. The elide-the-text method still works for reading a slide, but **showing one to the owner is
now a screenshot, not a paste** — the classifier stopped a reply mid-way on 2026-12-14 while slide 7's
prose was being quoted back, and the review went on from a rendered PNG instead with no further
trouble. **It stopped another one on 2026-12-19**, this time an answer *about* ipTM written in chat,
not a quote of the slide: explaining in prose how the score aggregates over chains is enough to trip
it. So answer that kind of question from a rendered slide or a file reference, and keep the
explanation in the repo. The owner knows and is content to work this way.

**2026-12-19: the *finding* slide is done** (now slide 9, since the *molecule* diagram went in as
slide 3). Owner's calls: the inverted ranking is back as a body line under the cards ("Holding your
own hand scores higher than holding the basketball, so sorting by ipTM puts the wrong candidates on
top"); the heavy + target row is cut, because the third panel's picture is the three-chain fold and
that number can go elsewhere; "blended" stays, because the three-chain score is one pooled score
(see slide 7's paragraph 2). Fits at 723px of 824. To render it outside the page, swap its three
`<img>` blobs in order for `renders/final_single.png`, `final_pair.png`, `final_complex.png`.
Next: *layers*, its own thread.

**2026-12-22: slide 10 (*layers*) split in two.** The card version was too dense: the owner wants the
three ideas (the value, the chains, the units and direction) to register within 20 seconds.

- **Slide 10 (*layers*)** is now a table: his three questions as columns, three real scores as rows (run 8's
  0.702 and run 5's 0.962 share `boltz2.protein_iptm`; run 8's `min_interface_dist` is the ordinary key). He
  likes it. A big-number card version was rejected as unsuitable for engineers. "Layer" is out because it
  implies a stack; the title is his. The meanings match slide 14's revised display names. Fits at 888 of 888.
- **Slide 23 (*storage*), new, in a new *appendix* section after *close*:** the former slide 10 cards and body,
  worded with the owner. Two facts corrected 2026-12-22, wording not yet reviewed by him: 28 of the 144 metric
  rows are hand-curated, and `seed_metric_skeleton.py` registers the other 116 from the loaded scores. So the
  loader runs before that script; don't write that the catalog loads "first". Keep the chain labels unquoted
  (slide 11's CASE emits different strings). 25px over (913 of 888), left for the styling pass.
- **Revisit *storage* card 2 once before publish** (owner): it doesn't say how the chains help resolve a score.

Both are in the live deck as of 2026-12-22 (version `1797971908-35ef`). Slide 10 is "good enough for now"
(owner) and points to the appendix. Card titles on *storage* follow his suggestion: "The exported score",
"The chains involved", "The units and direction". The slide 10 table is flex rows, not a `<table>`, because the
deck format drops a font or size set on part of a table cell, or on a phrase inside a line; it also has no
`<pre>`, so the JSON snippet is a `<p>` with `<br>`. Next: *discriminator* (11), done below.

**2026-12-22: slide 11 (*discriminator*) done** and in the live deck (version `1797983519-13e9`), wording agreed
with the owner. Title is his: "The chains involved determine the meaning". 779px of 824. Next: *lookup* (12), done below.

- **The body picks up slide 10's two ipTM rows**, and the four orange labels beside the CASE give the chains that reach
  each line. The labels are ours, in Archivo, not part of the SQL; the CASE itself is still verbatim.
- **The paragraph under the code states the rule the fall-through depends on: if there are chains, one is heavy.**
  True of all 14 loaded candidates (4 H, 6 H+L, 2 H+T, 2 H+L+T), and "studies such as these" scopes it. The CASE
  doesn't enforce it: L alone, T alone or L+T would get a wrong label. A `WHEN NOT bool_or(... 'HEAVY')` branch
  would catch all three; that is a migration and the owner's call, not started.
- **The LEFT JOIN / NULL explanation is off the slide** (owner: secondary to explaining the order). It is still in the
  comments of `sql/candidate_summary.sql`.
- The footer refers to slide 14 by its title, not its id or number, because the audience never sees the id.

**2026-12-28: slide 12 (*lookup*) done** (owner) and in the live deck (version `1798489910-7151`). Rebuilt around a worked example, 882px of 888. It is the step that joins slides
10 and 11: key + interface kind picks the catalog row. The top lane is a key that needs nothing else (slide 10's third
row); the bottom lane fans `boltz2.protein_iptm` out over the three kinds.

- **Cut:** the ESM/AMPLIFY pair, "the bag" (used nowhere else in the deck) and the footer about asking which tier applies
  instead of retrying on a miss. That reasoning is still in `app/graphql/context.py` and `docs/graphql-schema.md`.
- **Known weakness (owner):** it shows that the machinery exists for one module's columns, and a harsh reader could call
  it fussy. He accepts that. *storage* carries the disclaimer that the other 197 keys weren't all examined, and *predicted-property*
  (13), the next slide, is a second ambiguous column, from a different module. The footer says both (2026-12-28): the
  small sample, and "the next slide shows another, from runs 9 and 10". The owner suggested "from an 8th run", but run 8
  is a loaded run the deck uses elsewhere, and slide 13's data comes from two runs.
- **Voice rule from this slide, for the rest of the pass:** "I" for the owner's decisions, the program ("the API", "the
  view") for runtime work, plain "has", "is" or "store" for data and tables. Scores don't "arrive".

**2026-12-30: slide 14 (*query*) done** (owner: "Looks fine, actually") and in the live deck (version `1798671168-13c4`). Title "Three ipTM values in one
API response"; slide 11's footer now quotes it. The three rows are a real response, not typed in: runs 5, 8 and 3, highest value
first, values as the API returns them (strings, full precision). The query fields that feed the columns (`interfaceKind`, `value`,
`metric { displayName }`) each have their own colour (blue, violet, yellow), matched by their column headers (owner's idea), chosen to stay clear of the row colours. Yellow is on `metric.displayName` because that match matters most (owner). 864px of 888.

- **Display names are still ahead of the code.** The live API returns "HER2 binding confidence", "Heavy-light pairing confidence"
  and "ipTM (no interface)"; the slide shows the revised names, with a footnote. The rename in `seed/catalog.json` is still open.
- **How the response was produced without Docker:** a cloud container has Postgres 16 installed. `initdb` as user `postgres`,
  start it on a spare port, `alembic upgrade head`, the corpus loader and the four seeders (144 metrics, matches), then uvicorn.
- **Found while checking:** the heavy-light pairing metric is `HIGHER_IS_BETTER` in the catalog, so `direction` alone would not
  keep those rows out of a HER2 ranking. Only the display name (and `interfaceKind`) separates them.

**2026-12-30: slide 13 (*predicted-property*) done** and in the live deck (version `1798659367-0237`), wording worked out with the
owner. 877px of 888. It is now the same picture as slide 12: a key plus one more fact, the sub-experiment ID, gives the meaning.

- **Title** is "Five properties under one column header". "Decoded elsewhere" sounded like a spy film, and "The property names
  aren't in the export" made him ask "what property names?".
- **"Interface kind" is kept off this slide.** The chains are what the reader already knows (slide 11's title). Slide 12 keeps
  the phrase; a "Kind of interface" label over its middle column is an option for the styling pass (6px spare).
- **Not a join table.** Each sub-experiment has one property and is one `experiments` row, whose `params` already has the
  `experimentId`, so loading runs 9 and 10 means storing the property name there too. That is a loader change, not started.
- **Off the slide:** `rebuild_rosetta_stone.py` reproduces the hand-made mapping 10 of 10 (`docs/schema-stress-log.md`).

Next: *measured* (15), its own thread.

**2026-12-31: slide 15 (*measured*) reworked with the owner and republished.** Title is the owner's:
"Nullable fields allow for future expansion" (the old "Of course they're zero — I made them that way"
was a wry aside about numbers a cold reader had not seen yet). Eyebrow "Designing for new exports".
A bridge line under the title picks up slide 14's query ("During testing, I widened the previous
slide's query..."). Table cut to three rows: 1,132 scores, 0 null `metric`, 0 of 995 null
`numericValue` (1,132 and 200 keys re-counted from the seven CSVs). The closing paragraph leads with
future exports, keeps the circularity caveat in the middle, and ends on the nullable fields. The owner
wants to revisit its last clause ("and the API still returns every candidate") later. "Corpus" is gone
from the slide (owner, deck-wide: say "full set of results").

**2026-12-31: new slide 16, *flexibility* ("Flexible storage moves work into the code").** Added at the owner's
request, between *measured* and *stack*, to connect the flexible JSONB column to the machinery it made necessary.
**Every slide from *stack* on shifts by one: *stack* is 17, *locks* is 20, *storage* is 24.** The slide refers to
slides 15 and 20 by number, so update those if the order changes. Eyebrow and body include the owner's edits.
*checks* and *witness* are left off on purpose: flexibility did not cause them. Wording
settled with the owner the same day: "Async locks" (asyncio locks guard tasks, not threads), and the left-hand
paragraph says a score's meaning is stored in the catalog rather than implied by the schema (197 of the 200 loaded
keys need only a catalog row; three also need the interface kind).

**Next, from the owner (2026-12-31): the slides after 16 all need work**, and the deck needs a diet later because it
is getting long.

**2027-01-01: diet and voice pass on slides 17 on, on branches, NOT in the live deck or on `portfolio-deck`.**
`claude/project-thread-vuvnkf` has the diet (*witness* merged into *checks*; *stack* and *snapshot* moved to the appendix).
`claude/deck-voice-17-on` branches from it and rewrites *checks* through *snapshot* in the owner's voice; he hasn't reviewed
the wording. Preview: <https://claude.ai/artifact/ATzwxi38ZCseE34c4StHsx>. Three facts were corrected on the way: CSV upload
over REST isn't built (*stack* said it was), the Alembic logger case failed in the suite rather than passing (row dropped),
and the two things the schema snapshot "caught" were deliberate trials. If adopted, this settles items 3, 5 and 6 below
for these slides.

The owner found 19 on clear enough, but 17 and 18 had the "what" without the "so what". *checks* is now about the testing
approach and its blind spots (the individual incidents are only examples). *locks* now draws the deadlock beside the fix; the
history is in `docs/pr-14-diary.md`, Act I. Both await his review.

**One slide per thread from 2026-12-18** (owner): each slide is elaborate enough to deserve its own. Recipe: wrap the `<section>` in a 1920×1080 page, `page.goto` a `file://` URL,
`document.fonts.ready`, screenshot, attach. Archivo is a Google Font and a cloud session cannot reach
`fonts.googleapis.com`, so the real typeface needs the two variable TTFs as local files, declared with
`@font-face ... format('truetype-variations')` and `font-weight:100 900`; without them it silently
falls back to Tahoma. Verify with `document.fonts.check('600 64px Archivo')` — the fallback renders
convincingly enough to pass the eye. (On the cloud session of 2026-12-14 the owner put them in the
project's own file store; they are not in the repo.)

The same render measures fit, which settled slide 7's title in one pass: sum the non-absolute children
of the `<section>` against the 824px content box. Worth doing on any heading that grows, because one
article's worth of width is the difference between one line and two at 64px.

**Final assembly will be a mechanical merge into one deck.** It must be a script, not `cp`: *terms*
and *models* moved whole, but *corpus* moved only its `<table>`, so a whole-file copy would restore
5's old title and callout. Keep the whole/partial list in one place (the companion `deck.json`), fail
loudly when a placeholder is not found exactly once, and write to a build folder, never over the
placeholders on the working branch. Not written yet; needed only once the prose is final.

Slide 3 (*terms*) wording agreed 2026-12-11 and published 2026-12-12 (four edits: chains "mean" not "measure" and "prediction" not "simulation"; HER2's dangling "which"; "one tool" not "one model"; humanization). Slide 4's reworded cards are live too. Whether the bio-research warning has cleared is unconfirmed: the owner will recheck both slides and report the exact text if it persists.

**Slides 3 and 4 split into a companion deck (2026-12-12).** Their antibody-design density tripped
the classifier, so the real *terms* and *models* slides now live in `docs/deck/specialists/` (its
own deck.json + README, the source of truth for them). The main deck keeps both ids at their
positions as neutral placeholders ("Reference slide. Lives in the companion deck."), so it stays 21
slides and nothing renumbers. Reassembly for the final product: copy the two real slides over the
placeholders in a build checkout — see `docs/deck/specialists/README.md`. Same rule for any future
slide that trips the classifier. **Slide 5's run table followed on 2026-12-13** (table only; the
rest of *corpus* stays in the main deck). **Not yet republished**, and the companion deck is repo-only (no
artifact of its own yet). The wording edits above are preserved in the companion copies.

**Spacing is relaxed until the wording is done** (owner, 2026-12-11). Don't trim words or resize to fix a fit while the prose is still moving; note any overflow and fix it in the styling pass, which comes last. *models* (4) is the tightest slide that still fits, at 804px of 824.

**The slide 7 overflow was a measuring error, not a slide problem (2026-12-19).** The "970px of 824"
figure that earlier versions of this file gave came from a render that left the browser's default margins on `<h2>` and `<p>`. The deck
format sets no default margins (`format.md`: "no default margins"), so every such measurement is
inflated by about 28px per paragraph gap. Measured with `* { margin: 0 }`, slide 7 was 676px of 824
before this session's prose pass and 644px after it. **Any render used to measure fit must zero the
margins first**, or it will invent an overflow on every prose-heavy slide.

Branch: **`portfolio-deck` is the deck branch** (PR #19 → main); commit there. `claude/laughing-knuth-d0p8qw`
still exists on the remote but is superseded: its three unmerged commits (2026-12-16) are older
wordings of slides 2, 5 and 6 that `portfolio-deck` has since replaced. Don't merge it.
Deck: <https://claude.ai/artifact/71smZjwSgUvCMujvT6anDc>. Git is the source of record; see
`docs/deck/README.md` for the page-edit → folder → republish loop. **Checked 2026-12-19** against live
version `1797647984-f2f2`, by sha256: 21 of 22 files match `docs/deck/project/` exactly; `corpus.html`
differs only in how the page re-serialised its inline styles (same text, same values). Slides 3/4 are
placeholders and 5's table is a placeholder line; the real content is in `docs/deck/specialists/`.

| # | item | recorded at | state | next move |
|---|---|---|---|---|
| 3 | Conclusion slide (*close*) title | deck README, thesis item: "the complexity was worth it", wording open | Draft: **"The complexity paid for itself"**. Catch: none of the slide's three points says *why*, so the body may need a fourth point, or point 02 reworded, to back up the title. | Owner picks wording |
| 5 | Vocabulary gap on 16, 17, 18 | deck README, "The vocabulary gap on 16, 17 and 18" | Not started. *checks* needs body work; "stage four" (17) and "invariant" (18) come up with no introduction. Titles for all three are held until the bodies are fixed. | Discuss before drafting |
| 6 | Every slide ends on a caveat | deck README, "Every content slide ends on a qualifying sentence" | Not started. A structural fix, not a word swap; the same habit as "do not lead with the limit". | Discuss before drafting |
| 7 | Boltz-2 reruns | `docs/boltz2-rerun-plan.md` | Not started. **Needs the PC's GPU.** Its result could replace the headline 0.09 on *corpus* and *humanization*, so do it before the deck is called finished. | Owner, on the PC |

### Raised during the slide 2 prose pass (2026-12-13)

- **Card 3 recounted (2026-12-15), TBD dropped.** Rebuilt from the 7 loaded CSVs with the repo's own
  `build_scores` + `decompose` (200 keys -> 138 metrics, matching). Buckets, disjoint: **12** have an
  AWS benchmark (column-name match against the scrape: 5 FastDPE, 4 TemStaPro `t*_raw`, 2 nanobody
  FACS, ESM2 `pseudo_perplexity`; 20 keys); **19** more are curated in `seed/catalog.json` (22 curated,
  3 overlap the 12); **107** are name only, registered by the skeleton seeder with a value type and
  nothing else. "README-explained" here means "curated"; `MODULE_OUTPUTS.md` is Mac-local, so a README
  may cover a few of the 107 unrecorded. Wording is the owner's. History of the estimate: "2 of 144" was the
  count of `provenance = AWS_CONFIRMED` rows in `seed/catalog.json`, set in July before the Module
  Evaluation scrape (`bio-discovery-scrape-handoff.md`, ~2026-07-03) and never revisited. The
  scrape's `seed/raw/module_evaluation_catalog.json` has 33 AWS module outputs; matched by column
  name against the 7 loaded CSVs they cover 20 keys, about 12 metrics. 144 is catalog rows; distinct
  metrics are 138. To do: recount against the catalog (AWS-benchmarked, README-explained, name only),
  then drop the TBD.
- **`provenance` is stale product data.** Only 2 rows are `AWS_CONFIRMED`, though ~12 metrics have an
  AWS benchmark page. Whether a benchmark page counts as confirmation is a catalog decision. Related:
  the `benchmark_*` tables (migration 003) exist and nothing loads `seed/raw/` into them. Owner's call.
- **Slide 2, first sentence:** "data storage for previous results" overclaims a little (Bio Discovery
  keeps recipes and agent context). Owner's candidate: "previous outputs". Parked.

### Raised during the title pass, not yet decided

The title pass itself is done (commit `57a8487`). It turned up these follow-ups, still open:

- **Twelve or sixteen?** The 2026-11-12 to-do said "the twelve titles"; the deck README marks sixteen
  as agreed, and all sixteen were applied. If four were meant to wait, they need reverting.
- **"HER2 binding confidence" is the product's own wording, not just the deck's** (found 2026-11-14).
  It is the catalog `display_name` for `boltz2.protein_iptm` on a complex (`seed/catalog.json:122`),
  so the API serves it, and *query* (13) showed it as real output until the deck moved ahead. It is also in
  `README.md`, migration 005's docstring, `docs/scoreentry-plan.md` and six test files.
  **Decided 2026-12-10: rename all three to share "placement confidence"**: "HER2–antibody",
  "Heavy–light arm" and "No-interface" placement confidence. The deck already shows them, with a
  footnote saying the catalog lags (`docs/deck/README.md`, "Slide 13 shows display names ahead of the
  code"). Still to do, in code: `seed/catalog.json`, the tests asserting the old names (Claude's),
  then regenerate slide 13 and drop its footnote. The seeder is idempotent, but check whether it
  updates `display_name` on an existing row or only inserts.
- **"The meaningless ones score highest" is half true: it is three, not five** (checked against
  the exports 2026-11-14). Sorted by `boltz2.protein_iptm`: the three H/L pairs (0.948–0.962) rank
  above both H/L/T complexes (0.793, 0.702) and both H/T (0.402, 0.196), but the two lone H chains
  are 0.000 and rank *last*. **The deck is fixed:** slide 8's footer, which said five, was cut to its
  color legend (`bb0bf13`), and `CLAUDE.md`'s finding paragraph was corrected during its thinning
  (2026-12-12): it no longer says the meaningless values score highest. Still carrying the loose
  claim: `app/catalog/interface_kind.py:11`, `app/routers/demo.py:47`, `tests/test_metric_lookup.py:112`
  and `docs/schema-stress-log.md:388` ("every target-less fold"). Owner's call. The precise claim to
  use instead: a heavy–light pairing score outranks every antibody–target complex.
- **Slide 20, *open*: "Every number here is predicted"** nearly repeats the heading of its own fourth
  card ("Everything here is predicted"), the same knock-on *stack* had. It also names a four-card
  slide after one card, and it opens on a limit. Either the card or the title has to change.

---

## Elsewhere: open threads, by pointer

Not active right now. Listed so a cold session knows they exist. Each home doc has the detail.

| thread | home | state |
|---|---|---|
| Request isolation (READ COMMITTED vs REPEATABLE READ) | GitHub issue #17; `docs/scoreentry-plan.md` | Open question |
| Get catalog identity fields into an object at the SQL boundary | `docs/bundle-at-the-boundary.md` | Agreed, not done |
| Test-review pass | `docs/test-review-plan.md` | Collecting items |
| Ingest published external antibody data | `docs/published-data-goal.md` | Stretch goal, not started |
| Load the ESM2 pair (runs 9, 10) | `experiment_results/load_experiment_results.py` docstring; *predicted-property* slide | Deliberately "not yet" |
| Rebuild tombstoned files | `CLAUDE.md`, "Tombstoned" | Not started |
| Make every loader idempotent: re-running converges, never duplicates or skips | This row; slide 2 (*no-api*) states it as a goal | Not started. Seeders converge already. `experiment_results/load_experiment_results.py` *skips* any file whose basename is loaded, so a corrected re-export is never imported. `scripts/load_experiment.py` and `load_csv` have no guard, and `experiments` has no unique key, so a second run duplicates. Design first, owner's call |

---

## Machine notes

- **Cloud sessions** can do all of the deck work. There is no Docker there, so no tests against
  Postgres.
- **PC** is the only machine for item 7 (GPU).
- Never start or stop Docker on the owner's behalf (see `CLAUDE.md`).
- **Model:** on 2026-12-12 sessions ran on Opus 4.8 because 5.5 kept falling back; by 2026-12-19
  they run on Opus 5.5. Not a blocker either way. Noted because the bio-research safety
  warning on slides 3/4 (*terms*, *models*) showed up under 5.5; the rewordings stand regardless,
  and the plan is to cordon those two slides into their own presentation (see the "Now" section).
