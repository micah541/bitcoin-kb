---
title: 'If everyone moves their coins into tripwire outputs, how does that settle the fight over Satoshi''s coins?'
type: basic
asked_as: 'how the trip wire somehow if everybody uses trip wire like the 19 million coins if those all go in the trip wire somehow that obviates the decision about Satoshi coins ... Do you have any idea what he''s talking about? How are those things at all related?'
summary: 'The tripwire never touches Satoshi''s coins; it only shuts off the elliptic-curve path inside the new output type, where every coin also has a hash-based (SHRINCS) path. The link is indirect. Today an elliptic-curve break would force every holder to choose between having coins stolen and backing a confiscatory fork, so the Satoshi-coins question gets decided in a panic by people whose own money is at stake. If nearly all active coins already sit in tripwire outputs, a break costs active holders nothing: their EC path turns off and they spend through SHRINCS, with no emergency migration. Only dormant coins (Satoshi''s, lost coins) remain exposed, so the question is no longer tied to everyone''s survival. Corallo''s stated aim is to lower the chance of a freeze, seizure or chain split over those coins. What he said on What Bitcoin Did is not checked word for word here.'
last_checked: 2026-12-17
confidence: medium
sources:
  - https://www.tftc.io/rabbit-hole-recap-432-bitcoin-tripwire-signature-debate
  - https://podcasts.apple.com/it/podcast/the-race-to-upgrade-bitcoin-before-its-too-late-matt-corallo/id1482455669?i=1000807491013
  - https://www.audioscrape.com/podcast/what-bitcoin-did/episode/the-race-to-upgrade-bitcoin-before-its-too-late-matt-corallo-75666
  - https://finance.biggo.com/news/282dbc2e7f4dd89a
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
related:
  - ../proposals/waystone.md
  - what-is-the-tripwire.md
  - could-satoshis-coins-be-drained.md
  - does-the-tripwire-force-everyone-into-the-new-output.md
  - ../people/matt-corallo.md
  - ../proposals/bip-361-legacy-sunset.md
  - ../sources/2026-12-13-faycal-what-survives-an-ec-break.md
---

# How does the tripwire relate to Satoshi's coins?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and makes SHRINCS backups optional, so the argument on this page applies to the Dec 7 design and to any opt-in tripwire added later, not to Waystone as posted.

**The setup that makes it click:** the tripwire never touches Satoshi's coins. They sit
in old pay-to-public-key outputs, and the tripwire only switches off the elliptic-curve
path *inside the new output type*, where every coin is also required to have a
hash-based SHRINCS path ([what is the tripwire?](what-is-the-tripwire.md);
[could Satoshi's coins be drained?](could-satoshis-coins-be-drained.md)). The link is
about who is at risk when the curve breaks, not about any rule acting on old coins.

**Without the tripwire outputs**, an elliptic-curve break (quantum or classical)
puts almost everyone's coins at risk at once. Every holder then faces the choice the
TFTC write-up of Corallo's Dec 11 comments describes: have funds stolen or support a
"confiscatory fork"
([TFTC, Rabbit Hole Recap 432](https://www.tftc.io/rabbit-hole-recap-432-bitcoin-tripwire-signature-debate)).
The freeze rule people would rush to write would sweep in Satoshi's coins too, and the
decision gets made in a panic by people whose own money is on the line.

**If nearly all active coins have already moved into tripwire outputs**, the same break
costs active holders nothing. The tripwire fires, their EC path turns off, and they
keep spending through SHRINCS, with no emergency migration. TFTC's paraphrase: "A
second emergency migration might also become unnecessary." The only coins left
exposed are ones nobody is moving: Satoshi's, other early coins and lost coins. So the
fight over those coins is no longer bundled with everyone's survival.

**What Corallo says he wants from that:** the write-up gives his goal as to "reduce the
chance that Bitcoin freezes or seizes coins associated with Satoshi, or tears itself
apart arguing about doing so," while stressing "The tripwire does not operate on those
old outputs." The What Bitcoin Did episode (Dec 14, 2026) lists the same topic: "whether
it could help avoid a chain split over freezing Satoshi's coins"
([show notes](https://podcasts.apple.com/it/podcast/the-race-to-upgrade-bitcoin-before-its-too-late-matt-corallo/id1482455669?i=1000807491013)).
Its tripwire chapter (1:05:00 to 1:16:16) is behind a sign-in on the transcript site, so
**his exact wording there is not checked here**
([transcript page](https://www.audioscrape.com/podcast/what-bitcoin-did/episode/the-race-to-upgrade-bitcoin-before-its-too-late-matt-corallo-75666)).

**What it doesn't settle (our reading):** the dormant coins are still exposed, and
someone still has to decide whether to freeze, rate-limit or leave them
([BIP 361](../proposals/bip-361-legacy-sunset.md);
[old-coins thread](../sources/2026-12-13-faycal-what-survives-an-ec-break.md)). Two
readings of "obviates" are possible. One: once no active holder uses the old EC paths,
turning them off costs only dormant coins, so a freeze becomes easy. The other, closer
to the write-up: with no active holder in danger, nobody is forced into a confiscatory
fork, so a freeze becomes less likely. Earlier in 2026 Corallo predicted the market
would end up burning unmigrated coins ([our page](../people/matt-corallo.md)), so which
outcome he expects now is unclear. Either way it depends on adoption: TFTC notes the
argument needs enough coins to migrate, and it creates no backup for anyone who
didn't.

## Isn't the whole fight about Satoshi's coins anyway?

(Asked as "the whole question is entirely about those coins not about coins that
haven't been moved and could've been moved ... how does that change anything am I
missing something big here?")

**The likely reading:** Corallo doesn't claim the tripwire saves Satoshi's coins or
settles their fate. Earlier in 2026 he said the community will "almost without
question" burn coins that never migrated, because the market will back the chain that
doesn't let a thief dump stolen supply ([our page](../people/matt-corallo.md)). On
that view a freeze of unmigrated coins is coming either way, and the tripwire only
changes **who gets frozen along with Satoshi's and lost coins**. If nearly everyone
active has migrated, almost no one with a key in hand loses anything, so the freeze
lands only on coins nobody is moving. TFTC's paraphrase of his Dec 11 comments speaks
of reducing "the chance that Bitcoin freezes or seizes coins associated with Satoshi",
which sits awkwardly with this; his exact words on What Bitcoin Did are not checked.

**The objection:** shrinking the collateral damage doesn't shrink the fight. Whether to
freeze Satoshi's roughly one million coins and other dormant early coins is itself the
contested question, on principle (property, "code is law") and not only because active
holders could be caught in it. Large holders are already split on it: Rob Hamilton and
most large holders oppose freezing, while Jameson Lopp and Michael Saylor have signaled
support, according to a Dec 9 write-up of Hamilton's Bankless interview
([BigGo](https://finance.biggo.com/news/282dbc2e7f4dd89a)). On that view the tripwire
removes the panic from the decision but leaves its hardest part, and the debate over
those specific coins stays as large as before.
