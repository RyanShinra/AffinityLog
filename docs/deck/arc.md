# The deck's story arc

The arc review comes **before** sentence-level edits. Work that starts from the details tidies
slides that might move, merge or go. Started 2026-11-12. Wording decisions still go in
`README.md` here; this file holds who the deck is for and the order it tells its story in.

## Decided

**Audience, primary: technical hiring people, ideally in biopharma.** The goal is a role somewhere
like Merck. The deck is a novelty that shows a backend engineer who took the science seriously.
**Secondary: general tech-stack hiring**, as a demonstration of what one person can build with AI
helping.

**Read alone, not presented.** Nobody narrates it, and there are no speaker notes to lean on.

### What those two answers imply

- **Overclaims cost the most with the primary reader.** A biopharma reader spots "binding" standing
  in for ipTM at once. The precision of the caveats is the selling point to that reader, so a wrong
  one undoes the whole pitch. The slide 7 title was fixed first for that reason (2026-11-14).
- **The caveats are a feature, but only if they are gathered.** Precision about what a number is
  *not* is what that reader is hiring for. Nine slides ending on a hedge reads as nervousness.
  The same hedges collected in one place reads as rigor. (Row 6 in the handoff.)
- **Read alone means the titles are the skim path.** A hiring reader with two minutes reads titles
  and the bold numbers. Reading the titles alone should tell the story; check every title change
  against that.
- **Read alone means the hook has to be on the page early.** Nobody is there to say "stick with me,
  it gets good on slide 8."
- **Two audiences, one deck.** The biopharma reader skips *terms*; the general tech reader needs it.
  That's an argument for keeping the reference slides but moving them out of the critical path,
  not for cutting them.
- **For the secondary audience, the AI split is part of the story.** Right now it appears once, on
  the cover ("How the work split"). Whether it needs to appear again is not decided.
  Reworded by the owner 2026-12-09: he designed the experiments; Claude explained the terminology
  and the Postgres concepts as the database was built. The earlier line naming the pieces he wrote
  by hand (the `CASE`, the CSV score parsing) was dropped in the rewrite, his call.

**Thesis plus method, with the method named up front (2026-11-14).** The deck has a second
thread, *measure, don't assert* (slides 8, 14, 16, 17, 20 and *close*'s point 03). It gets
introduced early, as the deck's "how", so later slides pay off a promise instead of arriving cold.
It lives in the cover's "How the work split" paragraph (settled 2026-12-09), which serves the
secondary audience too: building with AI is only impressive if the verification shows. The wording
names the method by instance rather than by slogan: "That complexity appeared when I widened a demo
page from three candidates to nine, a supposedly mechanical change, and it reshaped the schema."
"Supposedly mechanical" carries it: the finding came from looking, not from expecting a problem.
The thesis stays the headline. See "The cover rewrite" below for the facts behind each clause.

**Teaser, not a cold open (option C, 2026-11-14).** The deck keeps its order, with the turn at
slide 8. The cover paragraph now plants the surprise in plain English, with no jargon, so slide 8
pays off a promise. The same rewrite settles row 4: the paragraph now names the flexibility as well
as what it costs. Rollback point: `622cbab`, the commit before the change.

**The cover rewrite (2026-12-09, published 2026-12-10).** Both paragraphs were reworked together.
Drafts A/B/C for the "how" sentence (recorded in `21f2d9c`'s handoff) were dropped for the owner's
own rewrite, then checked against git. Each clause is there for a reason; keep them on a re-edit:

- **"higher than one gripping the cancer target"**, not "above every antibody gripping": compares
  an antibody with an antibody, and is true of the three heavy–light pairs against every complex.
- **"and the column can't tell them apart"** sets up "that distinction" in the next sentence.
- **"Serving that distinction through an API means looking beyond this one column"** is a second
  teaser, for slide 10: chain composition, from a sibling table, is what looks beyond the column.
  "through an API", not "external API": next to slide 2, "external" reads as Bio Discovery's API.
- **"from three candidates to nine"**: the *demo page* had three, not the design. Migration 003
  (`candidate_chains`, 07-13) predates the page (07-17). Nine is the candidates with structures on
  disk, not all fourteen.
- **"and it reshaped the schema"**: true by the commit dates. The finding is 07-31; the `iptm`
  rename and the `CASE` the same day, migration 005 and the corpus-seeded catalog on 08-01.
- **"as much a learning experience as a functional design" stays, deliberately.** The handoff had
  flagged it as reading like coursework; the owner kept it. Do not "fix" it again.

The fit was solved by width, not by cutting: both paragraphs went from 1300px to 1400px (778px of
824, rendered in Archivo). Rollback point: `21f2d9c`.

## Open, owner to answer

Nothing open right now.

## Observations from the first read (2026-11-12), not yet acted on

- **The hook is a footer.** The inverted ranking is the most striking fact in the deck. It is set at
  24px under the pictures on slide 8, after seven slides of setup. Two of those seven label
  themselves skippable, and the 0.09 headline is told twice (5 and 7).
- **The thesis stops at slide 14.** Slides 2–14 pay off "flexibility breeds complexity". Slides 15–19
  read as a separate story about rigor. A possible reframe: the same trade, one layer up. GraphQL
  lets the client pick the tree, which is why *locks* exists. The schema is code-first, so any
  annotation can change the contract, which is why *snapshot* exists. A hypothesis, not checked
  with the owner.
- ***predicted-property* (12) interrupts the build-up**, between *lookup* and the *query* payoff.
  After *query* it would read as "where the design runs out". Moving it means rewording its footer,
  which points at "the slide before this one".
- ***close* does not answer the cover.** Its three points are about method. A direct answer would
  call back to the inverted sort: the catalog is what makes ranking by ipTM honest.
  (2026-12-10: the cover now introduces the method, and point 03, keeping findings where someone
  can check them, belongs to that thread. That is a link, not yet an answer: the thesis half is
  still unanswered.)

## Beat sheet, as it stands

| # | slide | what it does in the story now |
|---|---|---|
| 1 | cover | states the thesis; plants the inverted sort and the slide-10 answer; names the method |
| 2 | no-api | the constraint; plants the *flexibility* half |
| 3–4 | terms, models | reference, both labelled skippable |
| 5–6 | corpus, anatomy | inventory: what came out |
| 7 | humanization | a science result, then "the next slide is why" |
| 8 | finding | **the turn** |
| 9–11 | layers, discriminator, lookup | building the answer |
| 12 | predicted-property | a side trip: the case the design doesn't solve |
| 13 | query | payoff |
| 14 | measured | self-audit |
| 15–19 | stack, checks, witness, locks, snapshot | engineering, told as a second story |
| 20 | open | limits |
| 21 | close | three things I did |
