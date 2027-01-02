# docs/ — what is in here and what to trust

Most of these were written *during* the work rather than after it, so several are handoff notes or
lab logs rather than reference documentation. That is useful — the reasoning is preserved — but it
means some describe a state the project has since moved past.

**Read `../README.md` first.** It is current by construction: every factual claim in it was verified
against the running database before it was written.

## Current — safe to rely on

| doc | what it is |
|---|---|
| [`handoff.md`](handoff.md) | **What is in flight and what is next.** A living doc, updated at the end of each session: the active work with each item's state and next move, plus pointers to open threads elsewhere. Finished items get deleted, not ticked, and decisions move to their home doc, so it should stay short. Start here to pick the work back up. |
| [`schema-stress-log.md`](schema-stress-log.md) | **Start here after the README.** A running log of what each of the 11 experiments revealed about the schema, newest findings at the bottom of each section. The 2026-07-31 entry is the ipTM discovery the whole design turns on. A lab notebook, not a tutorial — dense, but nothing else in the repo explains *why* the schema looks like this. |
| [`demo-biology.md`](demo-biology.md) | The biology behind the `/demo` page, written for a software engineer with no biology background. Includes the humanization trade-off the featured structures illustrate, a glossary of the score names, and explicit caveats about what these numbers are not. |
| [`recipe-topology-note.md`](recipe-topology-note.md) | Why recipe DAG *edges* are not stored yet, and what storing them would require. Still an open decision. |
| [`metric-heading-normalization.md`](metric-heading-normalization.md) | Why `(module, column_key) -> variant_kind` is a real invariant the schema cannot express, the composite-FK normalization that would make it structural, and why that migration is deferred in favour of a write-time check. Still an open decision. |
| [`type-safety-plan.md`](type-safety-plan.md) | **PR #15, shipped and merged 2026-08-25.** Making the domain vocabulary un-mistypeable: real enums for the 11 closed-set strings, `NewType` for the 49 identifiers, and the five stages it lands in. Carries the facts that took measuring — why moving `VariantKind` needs no migration, why `NewType` cannot cross into Strawberry. All five stages shipped. Two of its stated facts were wrong and are corrected in place. |
| [`scoreentry-plan.md`](scoreentry-plan.md) | **PR #16, shipped and merged 2026-09-19.** The ScoreEntry chapter: what is still unbuilt in the GraphQL layer, the order it has to land in, and why `Context.interface_kinds()` has to come first. Names what PR #15 handed over and did not close. All five stages shipped; the doc records what each stage's decisions turned out to be, including the 2/3 swap. One follow-up is open: issue #17, whether a request should be one snapshot. |
| [`bundle-at-the-boundary.md`](bundle-at-the-boundary.md) | **A good idea, agreed and not done.** Get the catalog's identity fields into a responsible object as soon as they leave SQL, rather than three call sites later. Carries the census of all five places they are created, the two that still produce raw tuples, and why `Heading`/`MetricIdentity`/`ScoreKey`/`HeadingAudit` are not one type despite sharing fields — which is how the drift started. |
| [`test-review-plan.md`](test-review-plan.md) | **A collecting doc, not a plan.** Items for the test-review pass that has been referenced since PR #13 without having a place to live. The theme added 2026-09-05: where a test reaches into an implementation, ask whether dependency injection would let it come through the front door — because a misaimed patch does not error, it passes, against the bug it was written to catch. Includes the `monkeypatch` inventory and the sites judged correct as they stand. |
| [`published-data-goal.md`](published-data-goal.md) | The stretch goal: ingest published external antibody data to test whether the schema is genuinely general rather than fitted to one vendor's export. Not started. |
| [`boltz2-rerun-plan.md`](boltz2-rerun-plan.md) | **Not started, two runs, needs the PC's GPU.** Boltz-2 computes a score for every pair of chains and the Bio Discovery export drops it, so the corpus's two three-chain ipTM values average the heavy–light interface in with the binding one. Re-running the two folds locally recovers antibody↔HER2 on its own and replaces the headline "humanization cost 0.09" with a number measured on the interface that matters. Carries the inputs, the command, what to capture, and what each outcome would mean. |
| [`graphql-schema.md`](graphql-schema.md) | **The committed GraphQL spec.** The SDL, the four decisions behind its harder choices, and the measurements those rest on. Written before any resolver existed, so it was reviewed as a document rather than as already-typed code. Supersedes the SDL discussion in `graphql-schema-handoff.md`. |
| [`schema-erd.md`](schema-erd.md) | Entity-relationship reference for the tables. Assumes some domain familiarity. |
| [`local-llm-setup.md`](local-llm-setup.md) | **Dev tooling, not the project.** Ollama + Continue in VS Code, per machine: the decisions that hold on both, what Continue 2.0.0's code actually sends to Ollama, and each machine's models, config files and measured speeds (Mac 2026-09-16, PC 2026-09-18). The PC is autocomplete-first — its 16 GB card cannot hold a chat model and the autocomplete model at once. Exists because none of that config syncs and the repo is the only channel between the machines. Both done. |

## Historical — accurate about their moment, stale about now

Kept because the reasoning is worth preserving, but do not treat them as descriptions of the current
state. Each carries a status banner at the top.

| doc | why it is stale |
|---|---|
| [`catalog-seed-plan.md`](catalog-seed-plan.md) | Written before any real experiment ran, so it plans to curate the catalog from module READMEs — guessing what modules *might* emit. That approach was inverted once real data existed: the corpus is now the source of truth for what exists, and READMEs supply only meaning. Its *mechanics* (JSON seed file, idempotent upserts on natural keys, two-pass name→id resolution) were followed and are still accurate. |
| [`graphql-schema-handoff.md`](graphql-schema-handoff.md) | The GraphQL layer was designed before the data landed. The type design and the "GraphQL is the apparent representation" principle still stand, but it describes a data model that predates migration 003 and states that no real candidate output exists. Its SDL is now committed separately in [`graphql-schema.md`](graphql-schema.md) — read that for the contract, this for the reasoning. |
| [`first-run-findings.md`](first-run-findings.md) | A deep analysis of the *first* real export (2026-07-04). Correct about that run; superseded in breadth by `schema-stress-log.md`, which covers all 11. |
| [`../bio-discovery-scrape-handoff.md`](../bio-discovery-scrape-handoff.md) | **The Module Evaluation scrape (~2026-07-03), at the repo root.** AWS's benchmark pages: how well each module output correlates with six wet-lab assays on AWS's DPBD dataset. The data it produced is current and lives in `seed/raw/` (33 module outputs, 190 benchmark rows); its schema plan is superseded (§5 says so). Nothing loads that data into the `benchmark_*` tables yet, and `provenance` was never updated from it: see `handoff.md`. Also the reason `catalog-seed-plan.md`'s "NOT scraped" line is stale. |
| [`aws-extension-letter.md`](aws-extension-letter.md) | Correspondence about extending the trial. Context only. |
| [`pr-13-diary.md`](pr-13-diary.md) | A narrative of PR #13 — what the metric-catalog chapter set out to be, the naming and layering conversations that reshaped it, and the max-effort review that found nine real bugs including one that predates the branch. Written as a record of *why the work kept moving*, where the commit messages record what changed. Primary source for the development blog. |
| [`pr-14-diary.md`](pr-14-diary.md) | A narrative of the `spring-cleaning-in-summer` branch, which closed all fifteen defects the PR #13 review found in its own fixes. The long half is one item — how a tripwire around a non-reentrant lock turned into `TaskSafeSession` — because a comment warning you not to do something is a design telling on itself; the epilogue covers the other fourteen. Primary source for the development blog, with PR #13's. |
| [`pr-15-diary.md`](pr-15-diary.md) | A narrative of the `type-safety` branch — twelve acts, written as each stage landed rather than after, and three review passes. The useful half is the corrections: two plan facts that were wrong, a stage reported as done that was not, and the same mistake (hand-listing what the code already knows) made three times. Primary source for the development blog, with PR #13's and #14's. |
| [`pr-16-diary.md`](pr-16-diary.md) | A narrative of the `score-entry-resolvers` branch — seven acts, the chapter where the API finally serves the 2026-07-31 finding. The useful half is one failure mode met five times: a check that passes while covering less than it claims (a mutation harness reading the wrong stream, a `-k` selecting two tests, `get_args` on a promoted NamedTuple running zero cases, four error-masking tests exercising an object that cannot occur, Alembic silencing the logger a test was watching). Also records a premise that was flatly wrong for a whole stage, and how running against the real corpus caught it. Primary source for the development blog, with #13, #14 and #15's. |
| [`handoff-081026.md`](handoff-081026.md) | A raw session transcript from the PC → Mac handoff mid-`Context.catalog()`. Every instruction in it is superseded by later commits on the same branch; kept for the record of how the two-machine workflow actually went. Carries a do-not-follow banner. |

## Not documentation

- `module_evaluation_review.xlsx` — a spreadsheet of AWS's per-module benchmark pages, the raw
  material for the `benchmark_*` tables that were deliberately never populated.

## If you are an AI assistant starting a session here

Read `../CLAUDE.md` (conventions, and how the owner prefers to work), then `../README.md`, then the
stress log. To pick up work in progress, read [`handoff.md`](handoff.md). Be aware that everything under **Historical** will contradict the README — the README wins.
Verify claims against the running database rather than against any document, including this one.
