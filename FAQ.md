# FAQ: beginner questions

Plain-language answers, one page each, listed in the words the question was first asked.
Each page links to the detailed pages. Newest at the bottom.

**Start here:** [Where does the debate stand? (as of 2026-12-12)](basics/where-does-the-debate-stand.md)

| Asked as | Plain answer |
|---|---|
| "Can you explain to me tripwire" | [What is the tripwire, in plain terms?](basics/what-is-the-tripwire.md) |
| "OK, so this is a transaction a single a single transaction" | [Is the tripwire a single transaction?](basics/is-the-tripwire-a-single-transaction.md) |
| "OK, who sends this transaction? Where does it come from?" | [Who sends the tripwire transaction?](basics/who-sends-the-tripwire-transaction.md) |
| "OK, so there's a known address are there already funds locked at this address?" | [Is there already money at the tripwire address?](basics/is-the-tripwire-address-funded.md) |
| "So it can be tripped manually by miners? What's the condition?" | [Can miners trip the tripwire on purpose?](basics/can-miners-trip-the-tripwire.md) |
| "OK now I'm more confused.  Does it automatically go into effect after 20 years?" | [Does the tripwire go into effect after 20 years?](basics/does-the-tripwire-activate-after-20-years.md) |
| "So if 10% of miners wanted to accept bribes ... Satoshi's coin could drained" | [Could Satoshi's coins be drained?](basics/could-satoshis-coins-be-drained.md) |
| "The biggest thing I've heard about tripwire is it forces everybody into a certain type of output ... Does every future output have to be [the new] type?" | [Does the tripwire force everyone into one kind of output?](basics/does-the-tripwire-force-everyone-into-the-new-output.md) |
| "Brandon Black ... and James O'Beirne keep saying that it's taking away the options of secp256k1 but you're telling me that we can still send to that" | [Why do people say secp256k1 is being taken away?](basics/is-secp256k1-being-taken-away.md) |
| "If 95% of miners decide they want more fees they could do that, but only if most users had moved to the new output type ... people would use [classic outputs] right" | [Could miners trip the tripwire just to earn more fees?](basics/would-miners-trip-it-for-fees.md) |
| "The biggest concern for me is on-spend attacks create massive reorg risk" | [Does tripping the tripwire create reorg risk?](basics/does-the-tripwire-create-reorg-risk.md) |
| "If someone can crack keys in 20 to 30 minutes ... pay a miner 100x the block reward to double spend by going back two blocks" | [Could a fast quantum attacker bribe miners to reorg recent spends?](basics/could-a-fast-quantum-attacker-bribe-a-reorg.md) |
| "Is there some kind of summary of the debate as it stands right now around the cryptography upgrade/transition proposed that you could recommend to me?" | [Where does the debate stand?](basics/where-does-the-debate-stand.md) |
| "I seem to remember Matt Corallo explaining ... why the freeze Satoshi coins was most likely outcome for game theory reasons" | [Matt Corallo: why a freeze (burn) is likely](people/matt-corallo.md) |
| "If there is an attack on elliptic curves ... does a 521 elliptical curve seed phrase need to be 24 or can it still be 12 words?" | [Does a curve attack weaken my seed phrase? Do 12 words still do for P-521?](basics/does-a-curve-attack-weaken-seed-phrases.md) |
| "If someone was you know the NSA or whoever was trying to rig this ahead of time is there any idea what they would be looking for about the prime number" | [Could the curves have been rigged?](basics/could-the-curves-be-rigged.md) |
| "There were four papers dropped by Anthropic regarding cryptography around November 30 ... the other three ... very supportive of the idea that lattice based cryptography is promising" | [Anthropic's four lattice papers](sources/2026-11-30-anthropic-lattice-papers.md) |
| "thread by Faycal?" | [What survives an EC break (Delving 3637)](sources/2026-12-13-faycal-what-survives-an-ec-break.md); [Smaller stateless SHRINCS (Delving 3454)](sources/2026-12-09-faycal-smaller-stateless-shrincs.md) |
| "including P 521 in the new proposal does the fact that that's inside of a root script ... also kill all of the multi Sigue and other things which ECDSA offers" | [Does a P-521 leaf lose ECC features?](basics/does-a-p521-leaf-lose-ecc-features.md) |
| "Very basic question if I have a single private key for an elliptical curve, can I also use that for all these types of signatures, including the hash based and snore" | [Can one key sign every scheme?](basics/can-one-key-sign-every-scheme.md) |
| "Does stateless imply, you are reusing the same key" | [Stateful vs stateless](glossary/stateful-vs-stateless.md#stateful-vs-stateless) (see "Does stateless mean reusing the same key?") |
| "I mean, what if you just assumed that every key was one time use and you would just spend the change back to a entirely new one" | [Stateful vs stateless](glossary/stateful-vs-stateless.md#stateful-vs-stateless) (see "Why not make every key one-time and send change to a fresh key?") |
| "OK Moore kind of basic question. This new transaction type is not tap. It's entirely new." | [Is P2MR a new output type?](basics/is-p2mr-a-new-output-type.md) |
| "OK, so it can still have arbitrary mini leaves" | [Is P2MR a new output type?](basics/is-p2mr-a-new-output-type.md) (see "Can it still have arbitrary leaves?") |
| "I'm sort of confused as to the reasoning why you couldn't bury a sex P2 56K one leaf down there somewhere because it's the whole point of these things I thought was privacy" | [Is P2MR a new output type?](basics/is-p2mr-a-new-output-type.md) (see "Why not just bury a secp256k1 leaf?") |
| "I need to be educated on the mechanics of actually satisfying of a tap route or a Merkel route script ... How does that get up to the route?" | [How a script-path spend reaches the root](basics/how-does-a-script-path-spend-reach-the-root.md) |
| "Ok when they say key oath in taproot how does anybody even know there is a key path" | [Taproot keys: p, P, t, Q](basics/taproot-keys-p-P-t-Q.md) (see "How does anyone know there is a key path?") |
| "If I understand correctly, every single tap transaction is as vulnerable to Q day as a 2009 pay to public key transaction" | [Is every Taproot output exposed?](basics/is-every-taproot-output-exposed.md) |
| "Ok so obviously tap root is DOA as far as workable solution" | [Is every Taproot output exposed?](basics/is-every-taproot-output-exposed.md) (see "So is Taproot dead?") |
| "the output is Q. Then you can sign with what P? ... doesn't that make you have to know pee anyway anyways?" | [Taproot keys: p, P, t, Q](basics/taproot-keys-p-P-t-Q.md) (see "Doesn't the script path need p anyway?") |
| "Where do you? What do you generate first Q or P or little P which one?" | [Taproot keys: p, P, t, Q](basics/taproot-keys-p-P-t-Q.md) |
| "how the trip wire somehow if everybody uses trip wire like the 19 million coins if those all go in the trip wire somehow that obviates the decision about Satoshi coins ... How are those things at all related?" | [How does the tripwire relate to Satoshi's coins?](basics/how-does-the-tripwire-relate-to-satoshis-coins.md) |
| "the whole question is entirely about those coins not about coins that haven't been moved and could've been moved ... how does that change anything am I missing something big here?" | [How does the tripwire relate to Satoshi's coins?](basics/how-does-the-tripwire-relate-to-satoshis-coins.md#isnt-the-whole-fight-about-satoshis-coins-anyway) |
| "https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789" | [Waystone](proposals/waystone.md) |
| "the fact that they didn't mention the SCCP25K1 curve is that because they don't use it or mention it because maybe it shouldn't be hinted it's fine" | [Chrome dropping P-256: does it say anything about secp256k1?](basics/does-chrome-dropping-p256-say-anything-about-secp256k1.md) |
| "Ok hashcover vs waystone give me summary" | [Hashcover vs Waystone](basics/hashcover-vs-waystone.md) |
| "When you say hashciver adds MR and shrinks do you mean separately" | [Hashcover vs Waystone](basics/hashcover-vs-waystone.md#does-hashcover-add-p2mr-and-shrincs-separately) |
| "This is using an unused opcode right" | [Hashcover vs Waystone](basics/hashcover-vs-waystone.md#does-it-use-an-unused-opcode) |
| "Would hashciver have a way to check if a q signature is involved? Is it that every single transaction has to be signed" | [Hashcover vs Waystone](basics/hashcover-vs-waystone.md#does-every-transaction-need-a-post-quantum-signature) |
| "Which types allow for more complicated operations" | [Which key types allow complex operations?](basics/does-a-p521-leaf-lose-ecc-features.md#which-key-types-allow-the-more-complex-operations) |
| "I heard there's this thing called index calculus in which you could basically solve an elliptic curve all at once" | [What is index calculus?](basics/what-is-index-calculus.md) |
| "Are the bagging possibilities described as a free semi group generated by three elements?" | [How do Waystone key types combine?](basics/how-do-waystone-key-types-combine.md) |
| "Free groups non abelian right" | [How do Waystone key types combine?](basics/how-do-waystone-key-types-combine.md#the-model-our-reading) |
| "https://github.com/futurepaul/bitcoinmath/pull/10 Can you look at this and tell me exactly they prove" | [bitcoinmath PR 10: the 50 shields](sources/2026-12-19-bitcoinmath-pr10-50-shields.md#what-is-actually-proved-by-kind) |
| "How is known attack phrases in lean" | [bitcoinmath PR 10](sources/2026-12-19-bitcoinmath-pr10-50-shields.md#how-is-an-attack-phrased-in-the-lean) |
| "They claimed Formally proved in Lean 4 that NIST P-521 has no known cryptographic backdoors ..." | [bitcoinmath PR 10](sources/2026-12-19-bitcoinmath-pr10-50-shields.md#the-no-known-backdoors-claim) |
| "MARA just posted that anthropic provided a quote formal security proof\" for shrinks is this a precise statement?" | [Anthropic crypto-notes: the SHRINCS proof](sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md#is-a-formal-security-proof-for-shrincs-accurate) |
| "Is it possible to say it's no weaker than sphinx?" | [Anthropic crypto-notes](sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md#is-shrincs-no-weaker-than-sphincs) |
| "Is it possible to design an ASIC that does elliptic curve computations?" | [Could an ASIC break secp256k1?](basics/could-an-asic-break-secp256k1.md) |
| "having the bear raw dog SECP256K1 option is only bad if one people use it and two – it is compromised and three – they either have used bad public key hygiene and exposed it or have failed to correctly include a PQC option right?" | [Is a standalone secp256k1 leaf controversial?](basics/why-is-a-standalone-secp256k1-leaf-controversial.md) |
| "I don't understand why we think everybody would fall into that category" | [Standalone secp256k1 leaf](basics/why-is-a-standalone-secp256k1-leaf-controversial.md#what-waystones-side-adds) |
| "Do wallets expose public keys privately when searching for balances" | [Do wallets leak public keys when checking balances?](basics/do-wallets-leak-public-keys-when-checking-balances.md) |
| "you wouldn't just need to know you'd have to know exactly the construction of the transaction to even know how to find it right" | [Balances under P2MR](basics/do-wallets-leak-public-keys-when-checking-balances.md#under-p2mr) |
| "is there a way in scripting or you could basically sign with just a hash which combines a transaction and a hash of just some secret key" | [Signing with just a hash and a secret](basics/can-you-sign-with-just-a-hash-and-a-secret.md) |

Earlier detailed questions (not beginner level) are in [questions/](llms.txt).
