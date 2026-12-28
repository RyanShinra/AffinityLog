# Handout notes

One section per slide, keyed by slide id. Each note sits under its slide in the emailed PDF,
so it is written for someone reading alone, in Ryan's voice. Edit freely, then rebuild with
`node docs/deck/family/handout/build-handout.js <fonts-dir> <out.pdf>` (see the script header).

## cover
This is what I've been up to when I say I'm talking to Claude. The slides go in order: the drug, the tool, the surprise, how I worked, and where it could lead.

## hook
An antibody is what your immune system makes after a vaccine. Herceptin is the same kind of molecule, made in a factory and aimed at one target: HER2, which some breast cancers overproduce. I never expected to produce a new drug; I wanted to see what this kind of tool actually produces.

## picture
The Y is the antibody. Only the tip of one arm does the grabbing, so the computer models just that tip (solid blue and green) and the piece of HER2 it touches (dark maroon). The tip is built from two protein chains, a heavy one in blue and a light one in green. They come back on slide 7.

## tool
"Recipe" is Amazon's word for a set of models run one after another: one proposes changes to the antibody, another predicts its 3D shape, another scores it. You see the results on screen, and there's a download button. That's all you get, which is why the next slide matters. Spending the units felt like The Price is Right: get as close to the budget as you can without going over, before time runs out.

## output
Imagine a test bench where every instrument prints its own report, with its own column names and layout. Often the column name is the only explanation of what a number means, since Amazon documents only a handful of them. The only way to get results out is to download the csv file by hand.

## flexible
The "junk drawer" is a single flexible column in the database (Postgres) that holds whatever names and values arrive. Storing the data turned out to be the easy part. The hard part was knowing what each number means, and the next slide shows why one label per column wasn't enough.

## finding
The score is called ipTM. It's the model's confidence that it placed separate protein chains correctly against each other, rolled into one number that covers every contact between them. Fold one chain alone and there's nothing to contact, so it reads zero. Fold the two halves of the antibody arm and they fit together very well, so it reads about 0.95. Add HER2 and the number now includes a harder contact, so it drops. The column name is the same in all three cases.

## fix
It's the same idea as gauge versus absolute pressure, psig versus psia. The database looks at which chains each prediction included and picks the right label, in a few lines of SQL that I wrote myself. Only 3 of the 200 column names need this. The other 197 mean the same thing every time.

## tradeoff
Drug makers juggle this kind of trade-off all the time: a drug the body tolerates against one that holds on tightly. These are predictions only, and part of the drop comes from the antibody's own two halves fitting a little less snugly, along with the grip on HER2. The database makes this comparison easy because it knows both predictions included the same pieces.

## teamwork
Claude is a very patient tutor that is sometimes confidently wrong, so my rule became "show me the number." The surprise on slide 7 went against what both of us expected, and we only found it because we looked at all the data instead of a few examples.

## future
I don't have a specific job lined up. The likely fit is backend work supporting the data side of a pharma or biotech company, building on this project and my current job. There's also a longer version of this deck for employers.

## thanks
In case you're wondering: no, I didn't cure cancer, and nobody does in 30 days. What I built is the boring, necessary part that keeps the results trustworthy.
