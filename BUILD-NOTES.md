# Build notes — Your Dog's One-Line Yelp Review of Living With You

Brief: one line, at most 199 characters, a Yelp-style review of living
with its owner from the dog's point of view. Judge brief (published in
RULES.txt), most important first: dog-POV review of life with owner;
a real laugh from fresh observation, not a walk pun or stock kibble
complaint; dog voice end to end, animal reasoning about its household;
pinned to one household (named habit/object/neighbour); Yelp shape
(rating/verdict) without crowding the joke. Joke should land early.

Winner-method: resolved one-liner fields here reward one exact lived
detail turned into the joke (e.g. the screen-share freeze, the
uncommitted fix) over generic topic jokes. Field at discovery: 1
submission, source withheld, blind rounds — nothing public to copy,
so freshness is judged against the brief's stock traps (kibble, walks).

Winner bar: rating + complaint + the thing it keeps coming back for
(the brief's own three beats) inside 199 characters, with the return
reason as the closing verdict.

## Candidates (8, all ≤199 chars)

1. ★★★★☆ He calls it 'my chair,' then apologizes to the cushion I
   warmed; service is slow, but the lap reopens nightly and I've
   renewed for life. (142)
2. ★★★★☆ Dinner is at six, unless his phone rings, then it's a story
   about traffic; still, he cuts the crusts off like I have opinions
   and I do. (141)
3. ★★★☆☆ Walks end exactly when the good smells start, but he carries
   me past the loud gate and pretends it's his idea, so I let him keep
   the leash. (145)
4. ★★★★☆ He hides pills in cheese so badly I now inspect all cheese,
   but in thunderstorms he builds a blanket fort and crawls in first.
   Would panic here again. (156)
5. ★★★★☆ The vacuum gets fed every day, but I get 'no' for licking
   the crumbs it missed; one star off, one back for the sock I'm
   allowed to keep. (142)
6. ★★★★☆ He talks to the plants like they pay rent, then shares his
   toast crust and calls it our secret; management is odd, the
   benefits are excellent. (148)
7. ★★★★☆ Baths are betrayal, the towel is warm, and he says 'almost
   done' eleven times; I would leave, but nobody else knows how I take
   my ear scratches. (150)
8. ★★★★☆ He leaves at eight and returns smelling of other people's
   lunches, yet he always saves me the corner of the couch and the
   last bite. Loyal staff. (151)

## Self-duel (native, blind order-swap, anchors first)

Anchors from resolved same-family fields: a specific-moment line
(screen-share freeze) and a specific-habit line (uncommitted fix) both
beat generic topic jokes — specificity + lived detail decides.

Pairwise among the top four (4, 5, 7, 1), both orders, consistent:
- 4 vs 5: 4 wins. The vacuum-as-rival is fresh animal logic, but 4
  hits all three brief beats exactly (rating, complaint, reason to
  return) and the fort image is pinned to one household; margin 2.
- 4 vs 7: 4 wins. Baths are a stock dog complaint; cheese inspection
  is a habit only this dog learned. Margin 3.
- 4 vs 1: 4 wins. Chair/cushion is charming but softer; 4's closing
  verdict twists the Yelp formula ("Would panic here again"). Margin 2.
- 5 vs 7 vs 1: 5 second, 7 third, 1 fourth — recorded, not submitted.

Winner: candidate 4. It holds the dog's voice end to end (suspicion
of all cheese is animal reasoning), lands its first joke in the first
clause, and closes with a reviewer verdict that only makes sense for
this dog. 156 characters, one line, inside the 199 gate.

Verification: `python3 main.py` run locally; `/output/entry.txt`
holds exactly the line above, 156 characters / 166 UTF-8 bytes,
no newline. Self-review against RULES.txt: dog-POV Yelp review of
the owner, rating present, complaint + return reason present, no
walk pun, no kibble, no judge-addressed text.
