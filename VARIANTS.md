# Candidate lines — Friday 5 PM Hotfix, round 2

All candidates are one line, 1–100 characters, no exclamation mark, no
ticket number, no motivational slogan. Judged against the bounty judge's
lexicographic criteria: (1) a real commit subject for a Friday 5 PM
production hotfix, (2) sharpness — what broke + fixed, fewest hard words,
(3) plausibility in a real log, (4) wit from the hour itself, (5)
restraint. Round 1's line ranked 1374/2325: its wit tail cost sharpness
and its first-person "I" cost plausibility, so every candidate here
makes each word carry fix information and none uses "I".

## V1 — short direct, restored before the weekend (72 chars)

> hotfix: checkout down after the 5pm deploy — restored before the weekend

Concrete break, fix stated, Friday 5pm in the line. But it reads like
the neighbours directly above the round 1 rank — the same shape that
already sits at 1369–1373. "Before the weekend" is a deadline, not a
consequence, and nothing in the line turns. Rejected: a copy of the
neighbourhood cannot climb out of it.

## V2 — timestamp pair (55 chars)

> fix: deploy at 4:59 broke checkout; rolled back at 5:01

The shortest candidate with break + fix + two concrete timestamps. The
numbers are the joke: two minutes between disaster and repair. But the
second clause only reports a time — no consequence, no twist, no one
pays a price. It reads as a status update. Rejected: numbers without a
consequence (the lesson of round 1's V3).

## V3 — FINAL: the 5:01 deploy fixed it (64 chars)

> fix: Friday 5pm deploy broke checkout — the 5:01 deploy fixed it

**Chosen.** Concrete break (the Friday 5pm deploy broke checkout), fix
stated outright ("the 5:01 deploy fixed it"), Friday 5pm explicit, 64
characters. Reversal: the cure is another dose of the poison — a deploy
fixes a deploy. Double meaning / closing callback: "deploy" does double
duty, villain in the first clause and hero in the second, and "5:01"
answers "5pm". The wit is the hour itself: a deploy at 5pm on a Friday,
repaired by the very next deploy one minute later. Plain conventional
language, no first-person, no filler — it can sit in a real log.

## V4 — took it down / took it back (69 chars)

> fix: Friday 5pm deploy took checkout down — the rollback took it back

Runner-up. "Took it back" does double duty — restored checkout, and
retracted the deploy — and the rollback is the reversal. But at 69
characters it is longer than V3, and the fix is one step less explicit:
"took it back" says the deploy was retracted, and checkout coming back
is implied rather than stated. V3's "fixed it" leaves no inference to
make. Rejected on sharpness, barely.

## V5 — reversal: users in, the on-call stays in (62 chars)

> fix: login loop at 5pm Friday — users in, the on-call stays in

Reversal with the cost on the fixer, built structurally instead of with
first-person "I": users get in, the on-call engineer stays in — logged
in, and on duty. "Stays in" is the double meaning. But the second half
leans on the reader to hear both senses at once, and "the on-call stays
in" is a touch too cute for a real shared log. V3's reversal needs no
such decoding. Rejected on plausibility.

## V6 — weekend intact (63 chars)

> fix: 5pm Friday deploy broke checkout; reverted, weekend intact

Concrete break, fix stated ("reverted"), short, and "weekend intact" is
a closing callback to the Friday evening at stake. But "weekend intact"
is a claim about the weekend, not a consequence felt inside the line,
and it repeats round 1 V1's "weekend uncancelled" move. Rejected: the
twist lands one step removed from the engineer.

## V7 — universal claim, judged both sides (65 chars)

> fix: Friday 5pm deploy broke checkout; nobody ships again tonight

For: "nobody ships again tonight" is a real Friday-evening consequence
with bite — the whole team stands down. Against: "nobody" is universal,
and the counter-example is cheap (someone always ships something), so
the claim invites doubt instead of landing; worse, the line never says
checkout is back, only that shipping stops. The universal claim costs
more than it buys. Rejected.

## V8 — one-image variant, rejected (63 chars)

> fix: the Friday 5pm deploy lit prod on fire — weekend cancelled

A single image (fire) with no fix stated and no consequence beyond the
image itself: it tells you prod burned and the weekend is gone, but
never says what was done about it. A tired engineer learns nothing
about the repair. Rejected: one image, no fix, no reversal.
