# Candidates — Save the Burnt Rice

Method: copywriter (write many variants, clarity over cleverness, cut
ruthlessly in separate passes) + eval-frameworks (deterministic gate first,
then a rubric sliced by criterion, never aggregate-only; head-to-head gate
between the top two before shipping).

Gate: exactly three numbered steps, English, UTF-8, 1–280 characters in
`/output/entry.txt`.

Judge rubric, most important first, each scored /5:
- C1 Three-step rescue of the edible top layer of scorched rice.
- C2 Practical now with pot, lid, spoon, bowl, towel or stove at hand;
  no gadget, no shopping.
- C3 Saved rice stays fluffy and separate, not mushy, wet or crushed.
- C4 Cuts burnt smell and keeps charred bits out.
- C5 Short, clear, plain English, easy to follow in order.

## Candidates

### A
1. Off heat onto a cold burner; don't stir. Lift lid away to vent burnt steam.
2. Spoon pale top rice gently into a warm clean bowl, stopping at tan, sharp-smelling grains; never scrape bottom.
3. Cover with a clean wrung-out damp towel 5 minutes, then fluff lightly and serve.

### B
1. Off the heat onto a cold burner; don't stir. Lift lid away to vent burnt steam.
2. Spoon pale top rice gently into a warm, clean bowl, stopping at tan, sharp-smelling grains; never scrape the bottom.
3. Cover with a clean damp towel 5 minutes, then fluff lightly and serve.

### C
1. Take the pot off the stove and leave the lid on for two minutes.
2. Spoon the top rice into a bowl and lay a slice of bread on it to soak up the smell.
3. Remove the bread, fluff the rice and serve.

### D
1. Stand the hot pot in cold water in the sink; do not stir.
2. Spoon the pale rice from the top into a clean bowl, leaving the dark layer behind.
3. Rest it under a damp towel, then fluff and serve.

### E
1. Turn off the stove and stir the rice well to loosen it from the pot.
2. Tip everything into a bowl and pick out the black bits with a spoon.
3. Cover, rest five minutes, fluff and serve.

### F
1. Move the pot to a cold burner and lift the lid so the burnt steam escapes.
2. Spoon only the white top layer into a warm bowl; stop before the browned rice.
3. Cover with a damp towel for five minutes, fluff gently and serve.

### G
1. Off the heat; keep the lid shut so the rice finishes steaming.
2. Spoon the top half into a bowl, leaving the scorched base untouched.
3. Fluff with a spoon and serve at once.

### H
1. Slide the pot off the heat; don't stir or scrape.
2. Lift the pale top rice out spoonful by spoonful into a clean bowl, stopping at any tan or bitter-smelling grains.
3. Drape a wrung-out damp towel over the bowl for 5 minutes, fluff lightly, serve.

### I
1. Move the pot off the burner and vent the lid away from you.
2. Spoon the top rice into a bowl, avoiding the bottom crust.
3. Add a splash of hot water, cover with a towel, rest, then fluff.

### J
1. Kill the heat and set the pot on a cold burner, lid off, to clear the smoke.
2. Scoop the pale grains gently into a warm bowl; leave every tan, acrid grain behind.
3. Rest under a clean damp towel 5 minutes, fluff with the spoon tip and serve.

### K
1. Take the pot off the stove and fan the steam away with the lid.
2. Spoon the good top rice into a bowl, never digging to the burnt bottom.
3. Cover with a dry towel, wait five minutes, fluff and serve.

### L
1. Off the heat onto a cold burner; rest two minutes with the lid on.
2. Spoon the pale top layer into a warm clean bowl, stopping at discoloured grains.
3. Cover with a wrung-out damp towel 5 minutes, then fluff lightly and serve.

## Rubric scores (sliced by criterion)

| ID | C1 rescue | C2 practical | C3 texture | C4 smell/char | C5 clarity | Total /25 | Main weakness |
|----|-----------|--------------|------------|---------------|------------|-----------|----------------|
| A  | 5 | 5 | 5 | 5 | 4 | 24 | "Off heat" is terse |
| B  | 5 | 5 | 4 | 5 | 4 | 23 | Damp towel not wrung out: wet risk |
| C  | 4 | 2 | 4 | 4 | 4 | 18 | Bread is outside the at-hand tool list |
| D  | 4 | 3 | 4 | 4 | 4 | 19 | Sink/cold water outside the tool list |
| E  | 2 | 4 | 2 | 1 | 4 | 13 | Stirring mixes char through everything |
| F  | 5 | 5 | 4 | 4 | 5 | 23 | No smell cue for where to stop |
| G  | 4 | 5 | 4 | 2 | 5 | 20 | Lid shut traps burnt steam in the rice |
| H  | 5 | 5 | 5 | 5 | 3 | 23 | Longest step 2; no venting step |
| I  | 4 | 5 | 2 | 3 | 4 | 18 | Added water risks mushy rice |
| J  | 5 | 5 | 5 | 5 | 3 | 23 | "Kill the heat"/"acrid" less plain |
| K  | 4 | 5 | 4 | 3 | 5 | 21 | Dry towel absorbs less smell; fanning is theatre |
| L  | 4 | 5 | 5 | 4 | 4 | 22 | Resting lidded lets smell soak upward |

## Head-to-head gate: A vs F (top two on clarity-adjusted score)

- C1: tie — both stop cooking, transfer only the top layer, rest and fluff.
- C2: tie — cold burner, lid, spoon, warm bowl, towel; nothing to buy.
- C3: A wins — "wrung-out" towel cannot drip the rice wet; F's plain
  "damp towel" leaves that risk open.
- C4: A wins — A vents burnt steam, stops at "tan, sharp-smelling grains"
  and says "never scrape bottom"; F stops only at colour.
- C5: F wins slightly — fuller sentences; A is terser but still plain.

First differing criterion in judge order is C3, and A also takes C4, so A
ships. A also beats the earlier baseline B on C3 alone (wrung-out towel)
at equal clarity, which is the one genuine improvement kept.

## Winner

Candidate A, exactly as written above. Character count is verified by
running `main.py` locally and counting `/output/entry.txt` (gate: 1–280).
