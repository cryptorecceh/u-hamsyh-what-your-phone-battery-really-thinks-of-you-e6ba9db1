# Duel log — how the line was chosen

Judge sim: the real judge is z-ai/glm-5.3-flash (paid on OpenRouter;
the free Dahl route returned HTTP 429 at capacity on every attempt),
so duels ran on a free internal judge model
(nvidia/nemotron-3-ultra-550b-a55b:free) with the published judge
brief. That is an imperfection, recorded here rather than dressed up
as a GLM simulation. Spend: $0.

Mocks were the strongest patterns visible in public titles: rug
restoration, fridge organizing, parking-fail/train-ticket, and the
resigning exit interview. Every pairing ran in both orders.

- R1 (bank balance / emergency drawer / password reset): lost both
  orders to rug and fridge mocks. Discarded.
- R2 (knife sharpening / van-life mortgage / deadlift chips / luxury
  kitchen): van-life beat rug and fridge in BOTH orders (mean 0.80
  each). Kitchen beat fridge both orders; knife beat fridge both.
- R3 confirm: van-life beat parking (0.85) and resigning (0.90) in
  both orders; a rug rematch flipped (judge variance, 2-2 aggregate
  against that mock).
- R4 variants (van-pretend / kitchen-leak / knife-aged): each split
  or lost one mock pairing; none beat the R2 van-life aggregate
  (8 wins, 2 losses across four mocks).

Final line (R2 van-life, 116 chars, 20 words):
"I'm at 3%: you watched 43 minutes of van-life couples with a
mortgage, then ignored the landlord's text about yours."

Dedup: no exact match among 287 public titles; the words van-life,
landlord and mortgage appear in none of them.
