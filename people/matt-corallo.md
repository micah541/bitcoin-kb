---
title: 'Matt Corallo (Spiral)'
type: person
summary: 'Long-time Bitcoin developer, now at Spiral (Block). In three early-2026 podcasts he argued that a future soft fork will "almost without question" disable the insecure elliptic-curve spend paths, burning coins that never migrated, Satoshi-era coins included. His reason is market game theory: anyone can write that soft fork, a split leaves two coins, and the market will back the one that doesn''t let a quantum thief dump stolen supply. Seed-phrase wallets could still prove ownership with a hash-based proof, so he expects mostly lost coins to burn. He says the decision belongs to the future community, not today''s developers.'
last_checked: 2026-12-17
confidence: medium
sources:
  - https://finance.biggo.com/news/282dbc2e7f4dd89a
  - https://www.tftc.io/rabbit-hole-recap-432-bitcoin-tripwire-signature-debate
  - https://podcasts.apple.com/it/podcast/the-race-to-upgrade-bitcoin-before-its-too-late-matt-corallo/id1482455669?i=1000807491013
  - https://stephanlivera.com/episode/719/
  - https://unchainedcrypto.com/is-nic-carter-exaggerating-bitcoins-quantum-risk-yes-says-one-core-dev/
  - https://podwise.ai/episodes/7271495
  - https://podbay.fm/p/citadel-dispatch/e/1768422902
  - https://antoinep.com/posts/pq_joint_statement/
related:
  - ../basics/how-does-the-tripwire-relate-to-satoshis-coins.md
  - ../basics/could-satoshis-coins-be-drained.md
  - ../proposals/bip-361-legacy-sunset.md
  - matt-odell.md
  - nic-carter.md
---

# Matt Corallo

Bitcoin developer for about fifteen years, now an open-source engineer at Spiral (Block).
We found no blog post from him on this; his argument is in three podcasts from early
2026, before the December design.

## His argument: why a burn (freeze) is the likely outcome

Corallo says "burn" rather than "freeze": a soft fork that disables the insecure
elliptic-curve spend paths, so coins that never moved to a quantum-safe path become
unspendable. The clearest version is on the
[Stephan Livera Podcast, SLP719](https://stephanlivera.com/episode/719/) (Feb 11, 2026).
That page has a full transcript, but its speaker labels are swapped (Corallo's turns are
labelled "STEPHAN"), and some passages are garbled.

- **It will happen:** "the Bitcoin community is kind of almost without question going to
  burn" insecure coins (turn at 20:44; the transcript reads "inscrip coins"). What's
  needed is "some soft fork in the future to disable the key path spends" (20:44).
- **Why, game theory:** someone will write the soft fork ("someone's gonna write the code
  to define a soft fork, right?", 23:19). That gives two coins, and "there's only value
  if there's one Bitcoin," so "the market has a very, very strong incentive to converge
  quickly." On the chain without the burn, stolen coins could mean "a ten, twenty,
  thirty, forty percent increase in supply active on the market"; "Law of supply and
  demand is pretty king" (23:19). A quantum operator would also have "investors who want
  their many billions of dollars of investment back," so "a lot of pressure to sell some
  of it" (27:19).
- **Why few honest holders lose:** "quantum isn't a risk for any wallet that uses a
  secret phrase," because its owner can prove knowledge of the seed with a hash-based
  proof, so the burn falls mostly on lost coins and non-seed wallets (28:21).
- **Early miners:** he suggests a commitment scheme so early holders can commit to a
  post-quantum key before the switch without revealing whether they hold the keys:
  "we don't wanna necessarily force this early miner to reveal whether they have the
  private keys" (37:05).
- **Who decides:** "it's up to the future Bitcoin community to decide these things"
  (50:07); today's developers can't bind them (18:02).
- **Timing:** wallets won't move until they must ("wallets aren't gonna start moving for
  17 years" even on a 20-year timeline, 23:19), so the pool of stealable coins will be
  large when the decision comes.

## Unchained with Laura Shin (Feb 22, 2026)

"Is Nic Carter Exaggerating Bitcoin's Quantum Risk? Yes, Says One Core Dev"
([Unchained](https://unchainedcrypto.com/is-nic-carter-exaggerating-bitcoins-quantum-risk-yes-says-one-core-dev/)).
This is most likely the interview Micah remembers. The episode page quotes his plan as
"you burn old lost coins, you burn anyone who hasn't migrated," and says "the community
that exists at the time" decides. Its full transcript is behind Unchained's paid tier, so
we have not read it.

A third-party summary ([Podwise](https://podwise.ai/episodes/7271495)) lists chapters
"Timing of post-quantum measures and the burn question" (17:47), "Community consensus
and the fate of lost bitcoin" (22:15) and "Hard forks and the market's role" (57:21), and
attributes these quotes to him: "it doesn't really matter because it's up to the market"
(28:45); "You just burn non-seed phrase wallets, which is fairly few"; and "You can't call
it trustless if a quantum computer can steal 5% of the coins and dump them on the market"
(01:01:55). **We have not checked these against the audio.**

## Citadel Dispatch CD188 (Jan 14, 2026)

"Corallo: Stealing Satoshi's Satoshis," hosted by Matt Odell
([episode page](https://podbay.fm/p/citadel-dispatch/e/1768422902);
[our Odell page](matt-odell.md)). We found no transcript. Chapter titles cover the same
ground: "Design choices hinge on whether insecure spend paths are frozen" (00:31:21),
"Freeze-or-not debate: social contract, market dynamics, forks" (00:39:34) and "Fork
economics: supply shocks, Satoshis coins, and market choice" (00:47:06).

## Relation to the December 2026 debate

His plan ("give future users post-quantum options" now, disable insecure paths later)
is close in spirit to the Dec 7 design. He signed AntoineP's Dec 3 "Joint statement
regarding Bitcoin's PQ migration" ([post](https://antoinep.com/posts/pq_joint_statement/);
[our Poinsot page](antoine-poinsot.md)), and the Dec 7 design's author list names a
"Matt" alongside the same first names, so he is very likely a co-author
([our page](../proposals/crypto-upgrade-design-2026-12.md)); the post gives first names
only. His burn applies to all old outputs, which no tripwire does; that is closer to
[BIP 361](../proposals/bip-361-legacy-sunset.md). We found no Delving post from him on
the December design.

## December 2026 podcasts

On Rabbit Hole Recap 432 (Dec 11) and What Bitcoin Did (Dec 14) he defended the
tripwire as a way to change the circumstances of a future dispute over Satoshi's coins:
if most active coins already have a SHRINCS backup, an EC break forces fewer holders to
choose between theft and a confiscatory fork
([TFTC write-up](https://www.tftc.io/rabbit-hole-recap-432-bitcoin-tripwire-signature-debate);
[WBD show notes](https://podcasts.apple.com/it/podcast/the-race-to-upgrade-bitcoin-before-its-too-late-matt-corallo/id1482455669?i=1000807491013)).
Explained in [how does the tripwire relate to Satoshi's coins?](../basics/how-does-the-tripwire-relate-to-satoshis-coins.md).
The WBD transcript was not readable here, so these are paraphrases.
Three days later sipa's revised proposal, [Waystone](../proposals/waystone.md) (Dec 17), dropped the tripwire.

**Objection:** if a freeze of unmigrated coins is inevitable, as his early-2026 argument
holds, the tripwire only limits who is frozen alongside Satoshi's and lost coins. It
does not settle whether to freeze those specific coins, which is the contested
question in its own right; large holders are already split on it
([BigGo, Dec 9](https://finance.biggo.com/news/282dbc2e7f4dd89a)). So it may understate
how large that fight would be.
