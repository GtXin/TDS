# Writer Profile — Satoshi Nakamoto

Profile date: 2026-12-06
Prepared by: Claude (Fable 5.2), for Sid, with writer-skill-maker
Profile version: v2

## Part 1 — Samples

| ID | File path | Title or description | Genre | Audience | Date | Words | Polished or raw | Complete piece? | Role |
|---|---|---|---|---|---|---|---|---|---|
| S1 | `/Users/coder/Public/EngineGit/obisidianCodex2MD/multi-agent-system/src/Nakamoto/bitcoin.pdf` | Bitcoin: A Peer-to-Peer Electronic Cash System | Technical design paper (whitepaper) | Cryptography and distributed-systems readers | 2008 (the text says "as of 2008") | 2,873 prose words in 38 paragraphs (abstract and 12 sections); 89 more in one numbered list | Polished | yes | build (sections 1–5, 9–12 and the abstract: 2,284 words, 31 paragraphs, 106 sentences); test, folded in (sections 6–8: 589 words, 7 paragraphs, 24 sentences) |

- Total words: 2,873 prose words (word counts by whitespace; the counting script's letter-token count is 2,866).
- Subjects covered: one — an electronic cash system (payments, cryptography, networks, probability).
- Genres covered: one — technical design paper.
- Test text held back: S1 sections 6 (Incentive, 236 words), 7 (Reclaiming Disk Space, 141 words) and 8 (Simplified Payment Verification, 212 words); the positional middle of the paper, 20.5% of the prose. Folded in at v2: all values below are counted over the whole of S1 (2,873 words, 38 paragraphs, 130 sentences) unless a row says otherwise.
- Known limits:
	- One piece, one genre, one subject. Every rule here is a tendency of this paper; nothing was confirmed across a second sample, so no row can reach High confidence and writer habits cannot be separated from topic habits.
	- Text extracted from PDF. Runs of spaces were collapsed to one, so quotes are exact in characters and punctuation but not in spacing. In the source every full stop inside a line is followed by two spaces (85 of 85).
	- Equations, C code, result tables, figure labels, the numbered list and the reference list were set aside and are not in the counts. Two equations extracted garbled; they are not quoted.
	- Fonts are not carried by the extraction, so bold and italics in the body cannot be confirmed.
	- The author name is a pseudonym; nothing is known of the writer beyond this text.

## Part 2 — Core dimensions

### M5 Punctuation profile
- Rule: Punctuate with commas and full stops only. Use a colon to introduce a list, a formula or the named answer; allow at most one semicolon in a whole paper; never use em dashes, parentheses, question marks or exclamation marks. End a one-line lead-in to a formula, code or a table with three dots.
	- Condition: The three dots appear only on lead-in lines that hand over to non-prose material. Square brackets are used only for citation numbers.
	- Value: per 1,000 words — commas 41.5, semicolons 0.3 (1 in total), colons 2.1 (6), em dashes 0, parentheses 0, question marks 0, exclamation marks 0, ellipses 1.0 (3)
	- Evidence: counted by script over all of S1, 2,873 words; "The tie will be broken when the next proof-of-work is found and one branch becomes longer; the nodes that were working on the other branch will then switch to the longer one." (S1); "at most two outputs: one for the payment, and one returning the change, if any, back to the sender" (S1); "Converting to C code..." (S1)
	- Per-sample numbers: one sample; all six colons either end a lead-in line (4) or introduce a named item inside a sentence (2).
	- Counter-example: the single semicolon above; it joins two halves of one event.
	- AI contrast: a model reaches for an em dash or a parenthesis to insert a gloss. This writer inserts a gloss between commas or not at all.
	- Confidence: Partial — one sample, 2,873 words

### F1 Person and pronouns
- Rule: Write as "we", meaning the author proposing and designing the system: "We propose", "We define", "We need", "We consider". Never use "I". Never address the reader as "you". Describe every other actor in the third person by role (the payee, the sender, a user, an attacker, nodes), and refer back to a single role as "he".
	- Condition: "We" opens a sentence when the text takes a design step or starts a new line of analysis; in between, the system and its actors are the subjects, and a section that only describes how the system runs may have no "we" at all (sections 6–8 have one "we" and two "our" in 589 words).
	- Value: dominant person: third person with an authorial "we"; per 1,000 words — I 0, we 7.0 (20), you 0; our 1.4; he 5.6 (16), his 1.8, him 1.1; "we" refers to the author as proposer, twice widening to anyone analysing the problem ("we can see")
	- Evidence: "We define an electronic coin as a chain of digital signatures." (S1); "We need a way for the payee to know that the previous owners did not sign any earlier transactions." (S1); "An attacker can only try to change one of his own transactions to take back money he recently spent." (S1)
	- Confidence: Partial — one sample, 2,873 words

### F2 Contractions
- Rule: Contract now and then, about once every 300 words over a whole piece (a short section may have none or three), and only where a sentence says what a person or a node can't, doesn't or will do. Keep "cannot", "do not", "does not", "are not" in statements about what the system is or requires.
	- Condition: Contracted forms sit beside actors: the payee, we, he, they. System properties are written out in full. Both forms can appear in one sentence.
	- Value: mixed, minority contracted. Negatives: 6 contracted (can't 3, doesn't 2, don't 1) against 15 written out (are not 4, cannot 3, do not 3, does not 2, did not 2, is not 1). Pronoun forms: they'll 1, they're 1, he's 1, it's 1; against they will 1, we will 2, we have 1, it is 2. 10 contractions in 2,873 words.
	- Evidence: "The problem of course is the payee can't verify that one of the owners did not double-spend the coin." (S1); "For our purposes, the earliest transaction is the one that counts, so we don't care about later attempts to double-spend." (S1); "If they're generated too fast, the difficulty increases." (S1)
	- Per-sample numbers: one sample; the 10 contractions fall in the abstract (1), section 2 (2), section 4 (1), section 8 (3) and section 11 (3). None in sections 1, 3, 5, 6, 7, 9, 10 or 12. Section 8 has three in two sentences about what a user can do.
	- Counter-example: "New transaction broadcasts do not necessarily need to reach all nodes." (S1) — an actor-free statement, written out.
	- AI contrast: a model picks one setting for the whole document: no contractions because the piece looks formal, or contractions throughout because it was told to sound human. This writer mixes them inside a formal paper.
	- Confidence: Partial — one sample, 2,873 words

### W1 Register
- Rule: Write plain technical English and let an everyday phrase in where it is the shortest way to say the thing: "hassling", "we don't care", "just like a bank", "out of thin air", "play by the rules". Do not polish these out, and do not add more than about one per 300 words.
	- Condition: The everyday phrases come when the text talks about people and money (merchants, banks, attackers, luck). Mechanism and mathematics stay in exact technical terms.
	- Value: plain to professional; mixes technical vocabulary ("computationally impractical", "nonce", "Poisson density") with colloquial phrases
	- Evidence: "Merchants must be wary of their customers, hassling them for more information than they would otherwise need." (S1); "with every transaction having to go through them, just like a bank" (S1); "such as creating value out of thin air or taking money that never belonged to the attacker" (S1)
	- Confidence: Partial — one sample

### W4 Concreteness
- Rule: Name the actor and the object in every sentence: a coin, a payee, a mint, a node, a block, a hash. When an abstraction is needed (trust, privacy, majority), tie it in the same or the next sentence to who does what.
	- Condition: The opening problem statement is the most abstract part (costs, trust, fraud); once the design starts, the nouns are things in the system.
	- Value: mostly concrete; abstractions grounded: yes
	- Evidence: "Each owner transfers the coin to the next by digitally signing a hash of the previous transaction and the public key of the next owner and adding these to the end of the coin." (S1); "A common solution is to introduce a trusted central authority, or mint, that checks every transaction for double spending." (S1); "With the possibility of reversal, the need for trust spreads." (S1)
	- Confidence: Partial — one sample

### W5 Signature words and phrases
- Rule: Give each thing one name and repeat it every time; never swap in a synonym. State what the design removes with "without" and what it depends on with "as long as". Announce a gap as "The problem … is", "We need", "What is needed is". Use "still" for what remains true or remains a weakness.
	- Condition: "as long as" carries the security condition each time the claim is restated. "without" attaches to the thing being designed out (a trusted party, redoing the work).
	- Value: counts in all of S1 (one sample, so "samples it appears in" is 1 for all): "proof-of-work" 16, never varied; "honest" 14 (honest nodes, honest chain) against "attacker" 17; "without" 12 (4.2 per 1,000); "still" 6; "as long as" 5; "catch up" / "catching up" 7; "at will" 2; "best effort basis" 2; "We need" 2 and "What is needed is" 1; "The problem" as sentence subject 2
	- Evidence: "As long as a majority of CPU power is controlled by nodes that are not cooperating to attack the network, they'll generate the longest chain and outpace attackers." (S1); "The system is secure as long as honest nodes collectively control more CPU power than any cooperating group of attacker nodes." (S1); "We have proposed a system for electronic transactions without relying on trust." (S1)
	- Per-sample numbers: type-token ratio 0.391 over the first 1,000 words; "transaction(s)" 57, "nodes" 27, "chain" 23, "block(s)" 40 in 2,873 words.
	- Counter-example: the person receiving a payment is "the payee" in section 2 and "the recipient" or "the receiver" in section 11 (both within three paragraphs). The one-name rule holds for the system's parts, less for its people.
	- AI contrast: a model rotates synonyms to avoid repeating a noun (ledger, record, history; participants, peers, nodes). This writer repeats the same noun three times in a sentence if needed.
	- Confidence: Partial — one sample, 2,873 words

### W6 Avoided words
- Rule: Do not use formal connectives or gloss markers: no "however", "therefore", "thus", "hence", "moreover", "furthermore", "in addition", "for example", "i.e.", "e.g.", "that is". Do not use "because"; give the reason with "since", "so", "as" or a following sentence. Do not use the AI stock words listed under Value.
	- Condition: None seen; these are absent from the whole sample.
	- Value: each absent in 2,873 words: however, therefore, thus, hence, moreover, furthermore, in addition, additionally, for example, i.e., e.g., "that is" as a gloss, because; delve, leverage, crucial, pivotal, ensure, utilize, enhance, showcase, underscore, highlight, foster, seamless, comprehensive, landscape, notably, impact, insights. Present: "robust" 1; "facilitate" 1; "key" 5, all the cryptographic noun (public key, key pair), never the adjective.
	- Evidence: counted by script over all of S1 against the catalog's AI vocabulary list and a connective list; "The network is robust in its unstructured simplicity." (S1) is the one use of "robust"
	- Confidence: Partial — one sample; absences in 2,873 words are suggestive, not proof

### W8 Plain versus dressed verbs
- Rule: Use "is", "are", "has", "need", "can", and plain action verbs for what parts of the system do: sign, verify, broadcast, accept, work on, switch, catch up. Say "X is Y", not "X serves as Y".
	- Condition: The one dressed verb in the sample is in the abstract.
	- Value: plain; forms of "be" 40.1 per 1,000 words, forms of "have" 5.9; most common main verbs: is/are, need, can, propose, verify, accept, work on, consider
	- Evidence: "Proof-of-work is essentially one-CPU-one-vote." (S1); "A payee can verify the signatures to verify the chain of ownership." (S1); the exception: "The longest chain not only serves as proof of the sequence of events witnessed, but proof that it came from the largest pool of CPU power." (S1)
	- Confidence: Partial — one sample

### G1 Sentence length distribution
- Rule: Write most sentences between 11 and 30 words, centred on about 21. Keep a step together with its condition, its method and its consequence in one sentence, even when that takes 30 to 45 words; do not split it into two short sentences. One sentence in five runs past 30 words. Let roughly one in eight be 10 words or fewer: a flat statement of a property. Almost never go under 8 words.
	- Condition: The long sentences describe a mechanism step by step or state a cost with its consequences. The short ones state a property of the system.
	- Value: median 22 words; mean 22.1; range 4–47; under 8 words 3.1%; over 30 words 20.0%. Bands: 10 or fewer 12.3%, 11–20 28.5%, 21–30 39.2%, over 30 20.0%.
	- Evidence: counted by script over 130 sentences, all of S1; shortest typical: "The network itself requires minimal structure." (S1) / longest: "The cost of mediation increases transaction costs, limiting the minimum practical transaction size and cutting off the possibility for small casual transactions, and there is a broader cost in the loss of ability to make non-reversible payments for non-reversible services." (S1)
	- Per-sample numbers: one sample. Build text (106 sentences): median 21, over 30 words 17.0%. Sections 6–8 (24 sentences): median 24, over 30 words 33.3%, longest 47. The four sentences under 8 words are two flat statements and two lead-in fragments.
	- Counter-example: the 40-word sentence above is the only one that chains two -ing phrases and an "and there is" clause; the 47-word sentence in section 8 runs on "which … until … and".
	- AI contrast: a model keeps sentences in a 15–25 band or stages a short punch line after a long sentence. Here the short sentences are plain statements of fact in mid-paragraph, not punch lines.
	- Confidence: Partial — one sample, 130 sentences

### G2 Sentence openers
- Rule: Start half the sentences with the grammatical subject, most often "The" plus a system noun, or a bare plural ("Nodes", "Transactions"). Whenever a statement holds only under a condition or after an event, put that first: at least one sentence in seven opens with "If", "As long as", "Once", "While" or "As". Open about one in fifteen with a purpose ("To …,"). Start "We" sentences only where the author proposes, defines or begins an analysis, not to describe how the system runs. Do not start with a transition word (one "As such," in the whole paper), and never with "And", "But" or "So".
	- Condition: The purpose opener ("To compensate for …,") introduces a mechanism by the problem it answers. An -ing opener is used only for lead-in lines before formulas, code and tables.
	- Value: share of 130 sentences — subject 47.7% ("The" alone 25%), subordinate clause 16.9% (If 8, As 5, Once 4, While 2), pronoun 13.8% (We 10, He 3, They 2), prepositional phrase 8.5%, infinitive "To" 6.2% (8), -ing phrase 3.1% (4), demonstrative 3.1%, imperative 0.8% ("Suppose"); transition 1 ("As such,", counted by the script under "As"); And/But/So 0
	- Evidence: "To implement a distributed timestamp server on a peer-to-peer basis, we will need to use a proof-of-work system similar to Adam Back's Hashcash [6], rather than newspaper or Usenet posts." (S1); "If two nodes broadcast different versions of the next block simultaneously, some nodes may receive one or the other first." (S1); "Nodes work all at once with little coordination." (S1)
	- Per-sample numbers: one sample; classified by script from the first word, so "Normally" (1) and "Completely" (1) are counted as subject openers. Build text: subject 50.9%, subordinate 14.2%. Sections 6–8: subject 33.3%, subordinate 29.2%.
	- Counter-example: "Normally there will be either a single input from a larger previous transaction or multiple inputs combining smaller amounts" (S1) — the one adverb opener.
	- AI contrast: a model opens with "However,", "Additionally," or an -ing phrase to show the link. Here the link is carried by "If", "To" or the repeated noun.
	- Confidence: Partial — one sample, 130 sentences

### G4 Noun style versus verb style
- Rule: Describe the mechanism in verb style: an actor, a plain verb, an object, then "by" plus an -ing verb for the method. Allow noun style when stating costs and problems in the introduction.
	- Condition: Noun-heavy sentences cluster in section 1 (the problem with the existing system) and in section 11's probability statements.
	- Value: mixed, verb style in the design sections; words ending -tion, -ment, -ance, -ence, -ity: 46.1 per 1,000 (a third of them the topic word "transaction")
	- Evidence: verb style: "The network timestamps transactions by hashing them into an ongoing chain of hash-based proof-of-work, forming a record that cannot be changed without redoing the proof-of-work." (S1); noun style: "The cost of mediation increases transaction costs" (S1); "The proof-of-work also solves the problem of determining representation in majority decision making." (S1)
	- Confidence: Partial — one sample

### G5 Voice
- Rule: Use the active voice when a named actor acts (nodes, the payee, an attacker, we). Use the passive for what happens to transactions, blocks and messages when the actor is any node or does not matter. About one sentence in three contains a passive.
	- Condition: The passive names no agent ("are broadcast", "must be publicly announced"); "by" after a passive gives the means, not a person.
	- Value: 35.4% of sentences contain a passive (46 of 130); 20.2 passives per 1,000 words; used when the object of the action is the topic
	- Evidence: "Messages are broadcast on a best effort basis" (S1); "To accomplish this without a trusted party, transactions must be publicly announced [1]" (S1); active: "Nodes always consider the longest chain to be the correct one and will keep working on extending it." (S1)
	- Confidence: Partial — one sample, 130 sentences; counted by a pattern (form of "be" plus participle)

### I2 Stress position
- Rule: End the sentence on the concrete result or the limiting condition: the last words name a thing, a state or a "without / as long as / while" condition. Where a mechanism has a direct consequence, attach it as a comma plus -ing phrase that states a real effect ("forming a chain"), never a comment on importance.
	- Condition: The -ing tail appears in about one sentence in eleven, most in the abstract, section 1 and the conclusion.
	- Value: ends on the point; 10 of 130 sentences end in or contain a comma plus -ing consequence phrase
	- Evidence: "Each timestamp includes the previous timestamp in its hash, forming a chain, with each additional timestamp reinforcing the ones before it." (S1); "The receiver will be alerted when that happens, but the sender hopes it will be too late." (S1); "A certain percentage of fraud is accepted as unavoidable." (S1)
	- Confidence: Partial — one sample

### P1 Paragraph length
- Rule: Write paragraphs of 2 to 4 sentences, 55 to 110 words, one paragraph per step of the design. When a paragraph has more than four points to carry, join points into longer sentences; do not add sentences. Write the abstract and the conclusion each as one unbroken block of 8 to 9 sentences. Put a one-line paragraph before each list, formula, code block or table.
	- Condition: The long block is used only for the abstract and the conclusion. One-sentence paragraphs are lead-ins only (6 of 38), never emphasis.
	- Value: sentences per paragraph — median 3, range 1–9; words per paragraph — median 73, range 4–179
	- Evidence: counted by script over 38 paragraphs, all of S1; the abstract and the conclusion are 179 words each; lead-in: "The steps to run the network are as follows:" (S1)
	- Confidence: Partial — one sample, 38 paragraphs; a few paragraphs are split by a figure, which the extraction shows as a paragraph break

### P2 Paragraph opening move
- Rule: Open a paragraph by stating the mechanism or the point itself, in a sentence of about 11 to 24 words. Second choice: open by naming the problem or the need the paragraph answers. Never open with a question, a transition or a recap of the paragraph before.
	- Condition: A problem or need opens the paragraph where a new part of the design is about to be introduced; a scenario ("We consider …") opens an analysis.
	- Value: dominant move: states the mechanism or point (21 of 38, 55%); names a problem or need (6, 16%); one-line lead-in (6, 16%); sets the existing situation or a scenario (4, 11%); summary (1). Typical first-sentence length: median 18.5 words. Classified by hand over all 38 paragraphs.
	- Evidence: "The solution we propose begins with a timestamp server." (S1); "The problem of course is the payee can't verify that one of the owners did not double-spend the coin." (S1); "We now consider how long the recipient of a new transaction needs to wait before being sufficiently certain the sender can't change the transaction." (S1)
	- Confidence: Partial — one sample

### P4 Cadence
- Rule: Open the paragraph with a sentence shorter than the one that follows it; make the second or third sentence the long one that carries the mechanism (25 to 36 words); then come back to about 20. Drop in a flat statement of 4 to 9 words once every two or three paragraphs, and no more often. Long sentences may follow one another when each carries a full step.
	- Condition: The first sentence is shorter than the second in 23 of the 32 multi-sentence paragraphs. The pattern breaks in the abstract and the introduction, which open on a long sentence.
	- Value: recurring shapes, sentence lengths in words: 11, 34, 12 — 9, 30, 20, 21 — 13, 18, 4, 18, 23, 34, 20 — 18, 35 — 9, 39, 37 — 12, 47, 39 — conclusion: 12, 27, 36, 8, 8, 27, 22, 27, 12. Longest run of sentences over 25 words: 2 in the build text, 5 across sections 7 and 8.
	- Evidence: the 11, 34, 12 paragraph: "We define an electronic coin as a chain of digital signatures." (S1) then "Each owner transfers the coin to the next by digitally signing a hash of the previous transaction and the public key of the next owner and adding these to the end of the coin." (S1) then "A payee can verify the signatures to verify the chain of ownership." (S1)
	- Per-sample numbers: one sample; sentences of 10 words or fewer: 16 of 130.
	- Counter-example: section 1 opens 22, 21, 14, 40 and the paragraph after it 34, 23, 27, 21: long first sentences where the text argues about the existing system and has no mechanism yet.
	- AI contrast: a model evens the lengths out, or sets a short sentence at the end of a paragraph as a punch line. Here the two 8-word sentences of the conclusion sit side by side in the middle.
	- Confidence: Partial — one sample, 32 multi-sentence paragraphs

### S1 Hedges
- Rule: State how the system works without hedges. Hedge only a statement about how often something happens or how people will behave, with one plain word or phrase: "may", "probably", "typically", "normally", "not necessarily", "almost"; for an expectation short of certainty, "should" or "ought to". Never stack two hedges.
	- Condition: "could" and "would" are conditional (what an attacker could do, what would be needed), not hedges on the writer's own claims.
	- Value: 4.9 per 1,000 words by the script's hedge list, of which "could" is 6 of 14 and is conditional in every case; real hedges about 3.1 per 1,000 (may 2, probably 1, typically 1, almost 1, potentially 1, not necessarily 1, ought to 1, should as expectation 1); single, never stacked; what gets hedged: frequency and the behaviour of people, businesses and attackers, not mechanism
	- Evidence: "If two nodes broadcast different versions of the next block simultaneously, some nodes may receive one or the other first." (S1); "The incentive may help encourage nodes to stay honest." (S1); "Businesses that receive frequent payments will probably still want to run their own nodes for more independent security and quicker verification." (S1)
	- Confidence: Partial — one sample, 2,873 words

### S2 Boosters and intensifiers
- Rule: State the system's rules as absolutes: "always", "never", "the only way", "any", "all", "every". Use a casual booster ("of course", "obviously", "really", "essentially") about once per 500 words, without stressing it. Do not use "very", "extremely", "highly" or "significantly".
	- Condition: Absolutes attach to what honest nodes do and to logical necessity. Each absolute about security carries its condition ("as long as", "if a majority").
	- Value: 4.2 per 1,000 words by the script's list; the writer's boosters: never 3, always 1, of course 1, obviously 1, really 1, essentially 1, entirely 1, plus "the only way" 1, "purely" 1, "Completely" 1, "completely" 1; very 0, extremely 0, highly 0; flat superlatives: yes ("the longest chain", "the largest pool")
	- Evidence: "The only way to confirm the absence of a transaction is to be aware of all transactions." (S1); "Nodes are not going to accept an invalid transaction as payment, and honest nodes will never accept a block containing them." (S1); "The timestamp proves that the data must have existed at the time, obviously, in order to get into the hash." (S1)
	- Per-sample numbers: one sample; any 7, all 8, every 4, only 7 in 2,873 words.
	- Counter-example: "Completely non-reversible transactions are not really possible, since financial institutions cannot avoid mediating disputes." (S1) — an absolute softened by "not really".
	- AI contrast: a model softens a rule ("nodes generally treat the longest chain as valid") or adds weight words ("crucially"). This writer states the rule flat and puts the limit in a separate condition.
	- Confidence: Partial — one sample, 2,873 words

### S5 Reader address
- Rule: Do not address the reader. No "you", no questions, no "note that", no "let us". Assume a reader who knows hashes, public keys and basic probability, and explain only what is new in the design.
	- Condition: Two soft signposts are allowed: "It should be noted that" once, and "Suppose" once to set up a model.
	- Value: never addressed; implied relationship: technical peer
	- Evidence: "It should be noted that fan-out, where a transaction depends on several transactions, and those transactions depend on many more, is not a problem here." (S1); "Suppose a gambler with unlimited credit starts at a deficit and plays potentially an infinite number of trials to try to reach breakeven." (S1); you 0 and question marks 0 in 2,873 words
	- Confidence: Partial — one sample

### R2 Analogy
- Rule: Compare a new part to something familiar from money, institutions or games of chance, in one clause or one sentence, marked plainly with "just like", "similar to", "analogous to" or "such as". Do not extend the comparison past two sentences and do not explain it.
	- Condition: The analogy comes after the mechanism has been stated, as a placing of it, not as the explanation. In the calculation section the analogy is a named textbook model.
	- Value: sometimes — 7 in 2,873 words (about one per 410 words); source domains: banks and mints, newspapers, voting, gold mining, stock exchanges, gambling, a firewall; typical length: a clause or one sentence
	- Evidence: "The probability of an attacker catching up from a given deficit is analogous to a Gambler's Ruin problem." (S1); "This is similar to the level of information released by stock exchanges" (S1); "As an additional firewall, a new key pair should be used for each transaction to keep them from being linked to a common owner." (S1)
	- Per-sample numbers: one sample; markers used: "just like" 1, "similar to" 2, "analogous to" 2, "such as" 3. "analogous to" marks the two comparisons that map one process onto another (gold mining, Gambler's Ruin); "just like" and "similar to" mark a likeness to an institution.
	- Counter-example: "Proof-of-work is essentially one-CPU-one-vote." (S1) — a comparison made by coining a compound, with no marker.
	- AI contrast: a model writes "Think of it as a shared ledger that everyone can see" and carries it for a paragraph. This writer names the familiar thing and moves on.
	- Confidence: Partial — one sample

### R3 Humour, irony and understatement
- Rule: Write without jokes, irony or wordplay. The only lightness allowed is a plain colloquial word for an attacker's luck or a bank's behaviour.
	- Condition: None seen beyond the colloquial phrases recorded in W1.
	- Value: none; kind: none; target: none
	- Evidence: nearest instance: "With the odds against him, if he doesn't make a lucky lunge forward early on, his chances become vanishingly small as he falls further behind." (S1)
	- Confidence: Partial — one sample

### A1 Evidence types
- Rule: Support a claim by reasoning from how the mechanism works: state the rule, then what an attacker or a node would have to do to break it. Support the one quantitative claim with a derivation, code and a table of computed results. Cite earlier work by bracketed number for the parts being reused, not as authority for the claim.
	- Condition: Calculation is saved for one section near the end and promised earlier ("We will show later"). No claim rests on the writer's experience, on tests of a running system, or on what others say.
	- Value: over 10 claims classified by hand — reasoning from mechanism 8, calculation 1, analogy 1; data from measurement 0, personal experience 0, cited authority 0, bare assertion 0. Citations: 8 references, cited at 5 places in the text.
	- Evidence: "To modify a past block, an attacker would have to redo the proof-of-work of the block and all blocks after it and then catch up with and surpass the work of the honest nodes." (S1); "We will show later that the probability of a slower attacker catching up diminishes exponentially as subsequent blocks are added." (S1); "If the majority were based on one-IP-address-one-vote, it could be subverted by anyone able to allocate many IPs." (S1)
	- Confidence: Partial — one sample; binding is Mixed and no second subject was available

### A5 Specificity
- Rule: Name the exact component, algorithm or model (SHA-256, Hashcash, Merkle Tree, Poisson, Gambler's Ruin) and leave it unexplained. Keep numbers out of the prose except where a size or cost is being worked out; there, write the arithmetic inside the sentence with its inputs and its result. Put tables of computed results at full precision.
	- Condition: Numbers in running prose are symbols or thresholds ("+1", "-1", "0.1%") except in one paragraph of section 7, which estimates storage with seven numerals in three sentences. The tables carry seven decimal places.
	- Value: per 1,000 words — proper names and named methods 5.6 (16: Internet, Usenet 2, Adam Back, Hashcash, SHA-256, Merkle 2, RAM, Moore's Law, Binomial Random Walk, Gambler's Ruin, Poisson 2, C), exact numbers in prose 4.9 (14), dates 0.3 (1: 2008), places 0, quotations 0; numbers precise, sizes rounded with "about"
	- Evidence: "The race between the honest chain and an attacker chain can be characterized as a Binomial Random Walk." (S1); "If we suppose blocks are generated every 10 minutes, 80 bytes * 6 * 24 * 365 = 4.2MB per year." (S1); table values such as "z=5 P=0.0009137" are in the set-aside material of S1
	- Confidence: Partial — one sample; counted by hand from the script's list of capitalised words and numerals

### A6 Examples
- Rule: Give an instance only where the general statement would be unclear, attached with "such as" and usually as a pair joined by "or". Prefer a short scenario with a named role ("We assume the sender is an attacker who wants to …") to an example. Never write "for example".
	- Condition: Instances follow the point. Scenarios open the analysis they belong to.
	- Value: frequency: rare, 3 "such as" instances and 3 scenarios in 2,873 words; invented but realistic; source: the system's own use; after the point; usual number: two
	- Evidence: "A timestamp server works by taking a hash of a block of items to be timestamped and widely publishing the hash, such as in a newspaper or Usenet post [2-5]." (S1); "Even if this is accomplished, it does not throw the system open to arbitrary changes" (S1); "such as creating value out of thin air or taking money that never belonged to the attacker" (S1)
	- Confidence: Partial — one sample

### X1 Opening
- Rule: Open on what the thing would do, in one sentence of about 25 words with no lead-up. Follow with what existing means get right and where they fall short, then "We propose" with the method named. Open the body on the present state of the world, stated as a fact.
	- Condition: Seen once: the abstract, and the first paragraph of the introduction.
	- Value: move: the claim itself, then the gap, then the proposal; length: 26 words for the first sentence, the proposal by sentence 3; consistent across pieces: unknown, one piece
	- Evidence: "A purely peer-to-peer version of electronic cash would allow online payments to be sent directly from one party to another without going through a financial institution." (S1); "We propose a solution to the double-spending problem using a peer-to-peer network." (S1); body: "Commerce on the Internet has come to rely almost exclusively on financial institutions serving as trusted third parties to process electronic payments." (S1)
	- Confidence: Partial — one complete piece; the catalog asks for two

### X2 Ending
- Rule: End with one block that says what was proposed, in the past tense ("We have proposed", "We started with", "we proposed"), then lists the system's properties in short present-tense sentences, and stops on a plain statement of what the mechanism can do. No outlook, no thanks, no call to action. Phrases from the abstract may return almost word for word.
	- Condition: Seen once.
	- Value: move: recap of the proposal, then properties, then stop; length: 179 words, last sentence 12 words
	- Evidence: "We have proposed a system for electronic transactions without relying on trust." (S1); "Any needed rules and incentives can be enforced with this consensus mechanism." (S1); "The network is robust in its unstructured simplicity." (S1)
	- Confidence: Partial — one complete piece

### X3 Order of claim
- Rule: Put the claim first, then build the design one part per section, each section starting from the problem the previous one left open and ending when that problem is answered. Leave the mathematics to the next-to-last section.
	- Condition: Seen once. Section order: problem, transactions, timestamp server, proof-of-work, network, then consequences and side issues, then calculations, then conclusion.
	- Value: claim first; position: sentence 1 of the abstract, restated as the proposal in sentence 3 (under 3% of the way through)
	- Evidence: "In this paper, we propose a solution to the double-spending problem using a peer-to-peer distributed timestamp server to generate computational proof of the chronological order of transactions." (S1); hand-over between sections: "The solution we propose begins with a timestamp server." (S1); "To implement a distributed timestamp server on a peer-to-peer basis, we will need to use a proof-of-work system similar to Adam Back's Hashcash [6], rather than newspaper or Usenet posts." (S1)
	- Per-sample numbers: one sample; 12 numbered sections, 80 to 530 words; the abstract is 179 words.
	- Counter-example: sections 6 to 10 (incentive, disk space, light verification, splitting value, privacy) do not grow out of the section before; they are side issues placed after the main line.
	- AI contrast: a model writes an overview, parallel sections of equal size and a summary. Here each section exists because the last one left a hole, and sizes run from 80 to 530 words.
	- Confidence: Partial — one complete piece

### T1 Formality level
- Rule: Hold a middle level: correct, plain, impersonal in structure, with the occasional contraction and everyday phrase. No ceremony, no academic throat-clearing.
	- Condition: No shift seen inside the paper except that contractions and colloquial phrases gather where people are discussed (F2, W1).
	- Value: middle; shifts by context: unknown, one genre
	- Evidence: rests on W1, F2, M5 and G7; "For our purposes, the earliest transaction is the one that counts, so we don't care about later attempts to double-spend." (S1)
	- Confidence: Partial — one sample

### T4 Confidence
- Rule: Sound sure. State what the system does as fact, and state its limits just as flatly, as conditions and remaining weaknesses, not as doubts or apologies.
	- Condition: Limits are introduced with "as long as", "if", "still" and "The risk is that".
	- Value: assured; admits doubt openly: no doubt is expressed; limits are stated openly
	- Evidence: rests on S1 and S2; "Some linking is still unavoidable with multi-input transactions" (S1); "The system is secure as long as honest nodes collectively control more CPU power than any cooperating group of attacker nodes." (S1)
	- Confidence: Partial — one sample

### T5 Emotional tone
- Rule: Keep the tone cool and factual. Show no enthusiasm for the design and no praise of it. Let criticism of the existing system show only through word choice ("suffers", "hassling", "weaknesses").
	- Condition: The critical lean is confined to section 1 and the mint paragraph of section 2.
	- Value: cool; critical lean toward the existing system, neutral toward the proposal; feeling shown, not stated
	- Evidence: "it still suffers from the inherent weaknesses of the trust based model" (S1); "Merchants must be wary of their customers, hassling them for more information than they would otherwise need." (S1); "A certain percentage of fraud is accepted as unavoidable." (S1)
	- Confidence: Partial — one sample

## Part 3 — Extended dimensions

Layer 1 Mechanics

### M1 Spelling variant
- Rule: Spell with "-ize" (characterized, realizes) and otherwise leave British forms where they come naturally ("favour"). Do not normalise the mix to one convention.
	- Condition: Three instances only; treat as a tendency.
	- Value: mixed — "-ize" 2 (characterized, realizes), "-our" 1 (favour); no "-ise", no "-or" counterpart seen
	- Evidence: "The race between the honest chain and an attacker chain can be characterized as a Binomial Random Walk." (S1); "He ought to find it more profitable to play by the rules, such rules that favour him with more new coins than everyone else combined, than to undermine the system and the validity of his own wealth." (S1)
	- Confidence: Partial — three words in one sample

### M3 Numbers and units
- Rule: Write small counts as words in prose ("a single hash", "two outputs", "one block") and computed values as numerals. Use the percent sign. Join a unit to its number with no space (4.2MB, 2GB) but write "80 bytes" and "10 minutes" in full. Write multiplication with asterisks inside the sentence.
	- Condition: Numerals in prose appear with symbols, thresholds and the one storage estimate.
	- Value: words for one and two; numerals for computed values and sizes; "%" not "percent"; MB and GB joined to the number
	- Evidence: "at most two outputs: one for the payment, and one returning the change, if any, back to the sender" (S1); "Solving for P less than 0.1%..." (S1)
	- Confidence: Partial — one sample, few numbers

### M4 Abbreviations and acronyms
- Rule: Use common technical short forms without expanding them: CPU, IP, RAM, MB, GB, SHA-256, C. Do not use e.g., i.e. or etc.
	- Condition: None seen.
	- Value: never expands; habitual short forms: CPU (9), IP, IPs, RAM
	- Evidence: "If the majority were based on one-IP-address-one-vote, it could be subverted by anyone able to allocate many IPs." (S1)
	- Confidence: Partial — one sample

### M7 Quotation and emphasis marks
- Rule: Put a borrowed trade term in double quotation marks once, with the comma outside the closing mark. Otherwise use no quotation marks in the body.
	- Condition: Seen once, for the stock-exchange term tape, in section 10.
	- Value: double quotes for one borrowed term; punctuation outside the quote mark
	- Evidence: one instance in 2,873 words (S1, section 10); it is not reproduced here because the quote marks would break the quoting convention of this file
	- Confidence: Partial — one instance

### M8 Habitual errors and nonstandard usages
- Rule: Hyphenate the coined technical compounds every time (proof-of-work, peer-to-peer, double-spending) but leave ordinary compound modifiers open: "trust based model", "mint based model", "best effort basis", "inflation free". Do not repair a sentence whose grammar bends slightly to keep the order of thought.
	- Condition: The open compounds are consistent in the sample. Whether the writer would want the bent sentences fixed is unknown; keep new text grammatical, but do not over-tidy.
	- Value: recurring: open compound modifiers (trust based, mint based, best effort, inflation free); "hash-based" is hyphenated once; "double spending" appears open once against "double-spending" 4 times. Bent syntax: 3 sentences. One slip of the pen ("a constant of amount"), not to be imitated.
	- Evidence: "In the mint based model, the mint was aware of all transactions and decided which arrived first." (S1); "In our case, it is CPU time and electricity that is expended." (S1); "The proof-of-work involves scanning for a value that when hashed, such as with SHA-256, the hash begins with a number of zero bits." (S1); "The longest chain not only serves as proof of the sequence of events witnessed, but proof that it came from the largest pool of CPU power." (S1)
	- Confidence: Partial — one sample

Layer 2 Function words

### F3 Modals and auxiliaries
- Rule: Use "will" for what the system does next, "can" for what is possible, "need" for requirements, "would" and "could" for what an attacker or an alternative design would involve, and "must" for hard requirements. Use "may" only as the one-word hedge on behaviour described in S1; never "might".
	- Condition: "would" and "could" mark hypotheticals, mostly attacks.
	- Value: per 1,000 words — can 7.4, will 5.6, need/needs 5.0, would 3.5, could 2.1, must 1.8, should 1.1, cannot 1.1, may 0.7, ought to 0.4, might 0
	- Evidence: "To modify a past block, an attacker would have to redo the proof-of-work of the block and all blocks after it and then catch up with and surpass the work of the honest nodes." (S1); "If a node does not receive a block, it will request it when it receives the next block and realizes it missed one." (S1)
	- Confidence: Partial — one sample, 2,873 words

### F4 Conjunctions and sentence-initial And / But
- Rule: Join contrasts with ", but" inside the sentence. Never begin a sentence with "And", "But", "So" or "Or".
	- Condition: None seen.
	- Value: "but" 4.2 per 1,000 (12), all mid-sentence; "and" 17.2; "so" 0.4; sentences opening with And, But, So or Or: 0 of 130
	- Evidence: "These costs and payment uncertainties can be avoided in person by using physical currency, but no mechanism exists to make payments over a communications channel without a trusted party." (S1)
	- Confidence: Partial — one sample, 130 sentences

### F7 Negation
- Rule: Define the design by what it does away with: "without" plus the thing removed. State what an attacker cannot do as a plain negative.
	- Condition: "without" is more frequent than "no"; the contrast frame "not X but Y" is not used to set up a point.
	- Value: without 4.2 per 1,000 (12); not 5.3 (15); never 1.1 (3); no 1.1 (3)
	- Evidence: "Once the CPU effort has been expended to make it satisfy the proof-of-work, the block cannot be changed without redoing the work." (S1); "We have proposed a system for electronic transactions without relying on trust." (S1)
	- Confidence: Partial — one sample

Layer 3 Content words

### W2 Word length and origin
- Rule: Prefer the short common word (use, need, make, get, keep, run) and keep the long word where it is the exact technical term.
	- Condition: None seen.
	- Value: mean word length 4.88 characters; 17.7% of words have three or more syllables (script estimate)
	- Evidence: "The timestamp proves that the data must have existed at the time, obviously, in order to get into the hash." (S1)
	- Confidence: Partial — one sample; syllables estimated by rule

### W7 Jargon and technical terms
- Rule: Assume the field's vocabulary (hash, nonce, public key, digital signature, Poisson distribution). Define only the terms the paper itself introduces or uses in a special sense, at first use, in one sentence.
	- Condition: New terms are defined with "We define X as Y" or "A X works by …"; a second name is given once in commas ("a trusted central authority, or mint,").
	- Value: assumes; explains its own terms once; audience: people who already know cryptography
	- Evidence: "We define an electronic coin as a chain of digital signatures." (S1); "A timestamp server works by taking a hash of a block of items to be timestamped and widely publishing the hash, such as in a newspaper or Usenet post [2-5]." (S1)
	- Confidence: Partial — one sample; binding is Topic

Layer 4 Sentence grammar

### G6 Tense and aspect
- Rule: Describe the system in the simple present, its consequences with "will", and hypothetical attacks with "would". Use the past tense only to recap in the conclusion and to describe the older design being replaced.
	- Condition: None beyond the rule.
	- Value: dominant tense: simple present; "will" for consequence; past only in the conclusion and the mint paragraph
	- Evidence: "Nodes always consider the longest chain to be the correct one and will keep working on extending it." (S1); "In the mint based model, the mint was aware of all transactions and decided which arrived first." (S1)
	- Confidence: Partial — one sample; binding is Topic

### G7 Fragments and run-ons
- Rule: Write complete sentences. The only fragments are -ing lead-in lines before a formula, code or table, ending in three dots.
	- Condition: Lead-in lines only.
	- Value: fragments: 3, all lead-ins; one-word sentences 0; comma splices 0
	- Evidence: "Rearranging to avoid summing the infinite tail of the distribution..." (S1); "Converting to C code..." (S1)
	- Confidence: Partial — one sample

### G10 Parentheticals and interruptions
- Rule: Set a short aside between commas: a second name, "if any", "obviously". Never use parentheses or dashes for it.
	- Condition: Asides are one to three words, or a short "where" clause.
	- Value: occasional; device: commas; content: a second name, a qualification
	- Evidence: "A common solution is to introduce a trusted central authority, or mint, that checks every transaction for double spending." (S1); "The timestamp proves that the data must have existed at the time, obviously, in order to get into the hash." (S1)
	- Confidence: Partial — one sample

Layer 5 Information flow

### I5 Connectives
- Rule: Carry the logic with conditions and purposes, not with connective adverbs: "If …", "As long as …", "Once …", "To …,", "since", "so", ", but", "still", "then". Let a sentence follow from the one before without a marker when the repeated noun makes the link.
	- Condition: None seen; formal connectives are absent throughout.
	- Value: counts in 2,873 words — if 16, but 12, without 12, still 6, then 5, while 5, once 5, as long as 5, since 3, also 3, although 1, so 1, as such 1; however 0, therefore 0, thus 0, because 0, moreover 0, for example 0
	- Evidence: "Once the CPU effort has been expended to make it satisfy the proof-of-work, the block cannot be changed without redoing the work." (S1); "As later blocks are chained after it, the work to change the block would include redoing all the blocks after it." (S1)
	- Per-sample numbers: one sample.
	- Counter-example: "Completely non-reversible transactions are not really possible, since financial institutions cannot avoid mediating disputes." (S1) — one of only three uses of "since", the paper's reason word.
	- AI contrast: a model writes "However,", "Therefore," and "Additionally," at sentence starts. This writer has none in the sample.
	- Confidence: Partial — one sample, 2,873 words

Layer 7 Metadiscourse and stance

### S7 Questions
- Rule: Ask no questions, in headings or in text.
	- Condition: None seen.
	- Value: 0 per 1,000 words
	- Evidence: question marks: 0 in 2,873 words of S1
	- Confidence: Partial — one sample

### S9 Frame markers
- Rule: Announce structure sparingly and plainly: "In this paper, we propose", "We will show later that", "We now consider", "as follows". No "first, second, finally", no "in conclusion", no section previews.
	- Condition: A marker appears where a calculation is deferred or begun.
	- Value: light; forms: we propose 3, as follows 2, We will show later 1, We now consider 1, In this paper 1
	- Evidence: "We will show later that the probability of a slower attacker catching up diminishes exponentially as subsequent blocks are added." (S1); "The steps to run the network are as follows:" (S1)
	- Confidence: Partial — one sample

### S11 Evidentials
- Rule: Cite by bracketed number after the thing borrowed, with no reporting verb and no summary of the source. Name a person only when naming their tool.
	- Condition: Citations attach to reused components (timestamping, Hashcash, Merkle trees, a probability text), not to claims.
	- Value: names sources precisely; 8 references; no "according to", no "studies show"
	- Evidence: "To accomplish this without a trusted party, transactions must be publicly announced [1]" (S1); "To implement a distributed timestamp server on a peer-to-peer basis, we will need to use a proof-of-work system similar to Adam Back's Hashcash [6], rather than newspaper or Usenet posts." (S1)
	- Confidence: Partial — one sample; binding is Mixed

Layer 9 Argument and content

### A3 Handling objections
- Rule: Raise the attack or the difficulty in the writer's own voice, in one sentence, and answer it at once from the mechanism. State what remains unsolved as a fact.
	- Condition: The objection is always concrete (an attacker with more power, a lost message, a traced key), never a general "some may argue".
	- Value: states it fairly and answers; concedes the part that remains
	- Evidence: "Even if this is accomplished, it does not throw the system open to arbitrary changes" (S1); "It should be noted that fan-out, where a transaction depends on several transactions, and those transactions depend on many more, is not a problem here." (S1); "Some linking is still unavoidable with multi-input transactions" (S1)
	- Confidence: Partial — one sample

### A8 Reasoning pattern
- Rule: Reason as a chain of problem then solution: state what the existing means cannot do, add one part that fixes it, state what that part still cannot do, add the next part.
	- Condition: The chain runs through sections 1 to 5; after that the pattern is consequence, side issue and calculation.
	- Value: dominant: problem then solution, chained; second: scenario then calculation
	- Evidence: "The problem of course is the payee can't verify that one of the owners did not double-spend the coin." (S1); "We need a way for the payee to know that the previous owners did not sign any earlier transactions." (S1); "The solution we propose begins with a timestamp server." (S1)
	- Confidence: Partial — one sample

### A9 What is left unsaid
- Rule: Leave out the writer: no credentials, no history of the idea, no motivation beyond the technical problem, no acknowledgements, no future work. Leave out explanations of standard tools.
	- Condition: None seen.
	- Value: omitted: author background, related-work survey, implementation status, future work, acknowledgements; implies a reader who judges the design on its mechanism
	- Evidence: the conclusion ends on "Any needed rules and incentives can be enforced with this consensus mechanism." (S1) with no outlook; the introduction has no survey of earlier systems beyond one sentence on the mint
	- Confidence: Partial — one sample

Layer 10 Structure

### X4 Sectioning and length
- Rule: Use short numbered sections, one per component or issue, of very unequal size: as little as one paragraph, as much as the full calculation.
	- Condition: Seen once.
	- Value: about 2,900 prose words; an abstract and 12 sections; sections run from 80 words (Timestamp Server) to 530 (Calculations)
	- Evidence: counted by script; section sizes: 267, 286, 80, 316, 157, 236, 141, 212, 117, 173, 530, 179
	- Confidence: Partial — one piece; the catalog asks for three

### X6 Titles and headings wording
- Rule: Word a heading as a noun label of one to four words, in title case, with a number and a full stop before it. Word the title as the name of the thing, a colon, and what kind of thing it is.
	- Condition: Seen once. The title-case headings are this writer's own habit and are kept.
	- Value: label; 1–4 words; title case; numbered
	- Evidence: headings in S1: "3. Timestamp Server", "9. Combining and Splitting Value", "11. Calculations"; title "Bitcoin: A Peer-to-Peer Electronic Cash System" (S1)
	- Confidence: Partial — one piece

Layer 11 Formatting

### V2 Lists versus prose
- Rule: Write in prose. Use one numbered list only for a true sequence of steps, each step one full sentence, with no bold labels.
	- Condition: One list in the paper: the six steps that run the network, numbered "1)" to "6)".
	- Value: prose; one list of 6 full-sentence items, 89 words (3% of the text)
	- Evidence: list item in the set-aside material of S1: "New transactions are broadcast to all nodes."
	- Confidence: Partial — one piece

### V4 Tables, figures and code
- Rule: Put a small diagram after the paragraph it illustrates, without a number, a caption or a reference to it in the text. Give definitions of symbols as plain lines, code as a block, and results as plain columns.
	- Condition: Seen once.
	- Value: 7 diagrams, none captioned or referred to; one C function; three result listings
	- Evidence: no "Figure" or "Fig." in 2,873 words of S1; lead-in "Converting to C code..." (S1)
	- Confidence: Partial — one piece; binding is Topic

Layer 12 Whole-text summary

### T7 Density
- Rule: Put one new step of the design in each sentence and cut everything else. No restating of the previous paragraph, no summary sentence at the end of a section.
	- Condition: The abstract and the conclusion repeat each other; inside the body nothing is said twice except the security condition.
	- Value: dense; tight
	- Evidence: section 3 is one paragraph of 80 words for the whole timestamp server; "Block broadcasts are also tolerant of dropped messages." (S1)
	- Confidence: Partial — one sample

### T8 Readability
- Rule: No rule; cross-check only.
	- Value: Flesch-Kincaid grade about 12.2 (syllables estimated by rule) over all of S1
	- Confidence: Partial

## Part 4 — Context shifts

One genre and one audience were seen. The shifts below are between parts of the one paper.

| Context | Samples | What changes (dimension ID and new value) | What stays the same |
|---|---|---|---|
| Abstract and conclusion | S1 | P1: one block of 8–9 sentences, 179 words. I2: more -ing consequence tails. X2: past tense recap in the conclusion. | Vocabulary, absence of connectives, no reader address |
| Problem statement (section 1, mint paragraph) | S1 | G4: noun style. P4: long first sentences. T5: critical word choice. | Sentence length band, flat assertions |
| Design sections (2–5, 9, 10) | S1 | G4: verb style. P4: short opener then long mechanism sentence. F2 and W1: contractions and everyday phrases where people act. | Everything else |
| Calculation (section 11) | S1 | P1: short paragraphs and one-line lead-ins ending in a colon or three dots. F1: "he" for the attacker, most contractions. A1: derivation, code, table. | No hedging of the result; no connectives |

## Part 5 — AI-indicator tolerance map

| Indicator | Never / Sometimes / Uses / No evidence | Evidence or condition |
|---|---|---|
| Hedge stacking | Never | Hedges are single words; no stacked hedge in 2,873 words. "potentially" appears once, alone. |
| Filler affirmations | Never | 0 in the sample. |
| Hollow intensifiers | Never | very 0, extremely 0, highly 0, truly 0. Casual boosters ("really", "obviously") are used; see S2. |
| Overused AI vocabulary | Sometimes | "robust" once, in the conclusion; "facilitate" once; "key" only as the cryptographic noun. All other listed words absent. No cluster. |
| Faux-scholarly hedging and didactic disclaimers | Sometimes | "It should be noted that" once, to dismiss a possible worry. No "it is worth noting", no "it is important to". |
| Significance inflation | Never | No sentence says the work matters, marks a shift or plays a role. |
| Promotional register | Never | The proposal is never praised. |
| Vague authority attribution | Never | Sources are cited by number; no "experts", no "studies show". |
| Copula avoidance | Sometimes | "serves as" once, in the abstract. Elsewhere plain "is" (be-forms 40.1 per 1,000). |
| Participial clause tails | Uses | 10 of 130 sentences, each stating a concrete consequence of the mechanism ("forming a chain", "accepting the longest proof-of-work chain"). Never a comment on importance. |
| Em-dash overuse | Never | 0 em dashes. |
| Tricolon stacking | Never | Series are mostly pairs; no adjective triples. Not counted by script. |
| Negative-parallelism family | Sometimes | "not only … but" once, in the abstract; "rather than" and "instead of" once each, both against a real alternative named in the text. |
| Opening with a rhetorical question | Never | 0 questions. |
| Passive voice as a default | Uses | 35% of sentences, for what happens to transactions, blocks and messages; actors are active. A real habit with a condition (G5). |
| Performative enthusiasm | Never | No stated feeling anywhere. |
| Excessive balance / false balance | Never | Limits are stated as facts and the text moves on. |
| Transition inflation | Never | Furthermore, Moreover, In addition, Additionally, However: 0. One "As such," in the whole paper. |
| Conclusion mirroring and formula endings | Uses | The conclusion recaps the proposal and reuses sentences of the abstract. It does not begin "In conclusion" and carries no "despite these challenges" formula. |
| Platitude endings | Never | The last sentence is a claim about the mechanism. |
| Boldface overuse | No evidence | Fonts are not carried by the extraction. |
| Inline-header bullet lists | Never | The one list is numbered full sentences. |
| Title-case headings | Uses | All 12 headings are title-case noun labels; the writer's own habit. |
| Emoji as decoration | Never | None. |

Signs of human writing present in this writer (preserve these):

| Sign | Present? | Evidence |
|---|---|---|
| Plain copulas | Yes | "Proof-of-work is essentially one-CPU-one-vote." (S1); "There is never the need to extract a complete standalone copy of a transaction's history." (S1) |
| Plain verbs over stiff synonyms | Yes | get, keep, run, make, work on; "in order to get into the hash" |
| Superlatives and definitive claims | Yes | "The only way to confirm the absence of a transaction is to be aware of all transactions." (S1) |
| Casual hedges and intensifiers | Yes | "of course", "obviously", "really", "not really possible", "we don't care" |
| Wordy human constructions | Yes | "in order to", "It should be noted that", "There is never the need to" |
| Irregularity | Yes | Section sizes from 80 to 530 words; mixed contractions; US "-ize" beside UK "favour"; a slip left standing ("a constant of amount"); "the payee" becomes "the recipient" and "the receiver"; open and hyphenated compounds side by side; two sentences with bent grammar (M8) |

## Part 6 — Tensions

- Formal paper versus casual wording: the frame is impersonal and exact by default; a contraction or an everyday phrase enters when the sentence is about what a person, a business or an attacker does or wants — dimensions F2, W1, T1.
- Absolute claims versus stated limits: rules of the system are stated with "always", "never", "only"; every claim about security carries its condition in the same sentence or the next ("as long as", "if a majority") — dimensions S2, S1, T4.
- Active versus passive: active when a role acts; passive when a transaction, block or message is the topic and any node could be the actor — dimension G5.
- One name per thing versus drifting names: components keep one name throughout; people's roles may change name between sections — dimension W5.
- No -ing openers versus -ing lead-ins: sentences in paragraphs do not open with an -ing phrase; one-line lead-ins before a formula, code or a table do — dimensions G2, G7.
- Plain "is" versus the abstract: the body says "is"; the abstract allowed one "serves as" and one "not only … but". Do not treat those two as licence elsewhere — dimensions W8, Part 5.

## Part 7 — Fingerprint summary

| Rank | Dimension | What the writer does | Farthest from |
|---|---|---|---|
| 1 | X3 Order of claim / A8 Reasoning pattern | Claim first; then one part of the design per section, each answering the problem the last one left | AI default (overview, parallel points, summary) |
| 2 | I5 Connectives / W6 Avoided words | No however, therefore, thus, because, for example; logic runs on If, To, Once, as long as, but, still | AI default and the typical academic paper |
| 3 | W5 Signature words | One fixed name per component, repeated without synonyms; "without" and "as long as" carry the argument | AI default (synonym rotation) |
| 4 | S2 Boosters / T4 Confidence | Rules stated as absolutes, limits stated as flat conditions, no hedging of mechanism | AI default (soft hedges) |
| 5 | F2 Contractions / W1 Register | A few contractions and everyday phrases inside a formal paper, where people act | Typical academic paper and AI default |
| 6 | P4 Cadence / G1 Sentence length | Shorter opener, one long mechanism sentence, back to about 20 words; flat 4–9 word property statements in mid-paragraph | AI default (even lengths, staged punch lines) |
| 7 | M5 Punctuation | Commas and full stops only; no dashes, parentheses or questions; three dots on lead-in lines | AI default and most technical writers |
| 8 | R2 Analogy | One-clause comparisons to banks, mints, newspapers, votes, gamblers, marked "just like" or "analogous to" | AI default (extended, explained analogies) |
| 9 | A9 What is left unsaid | No author, no history, no praise, no future work | Typical academic paper |

Style in two sentences: A design is laid out as a chain of problems and fixes, claim first, in plain present-tense sentences of about twenty words that name the same few parts over and over (nodes, blocks, the chain, an attacker) and link by "if", "to", "once", "as long as" and "without" with no formal connectives at all. The claims are flat and absolute, their limits are stated just as flatly, and the formal surface is broken only by an occasional contraction or everyday phrase where people come into it.

Closest wrong reading: a standard academic computer-science paper. The difference: no related-work survey, no "however / therefore / thus", no hedged claims, contractions allowed, and the author is absent except as a "we" that proposes.

## Part 8 — Evidence log

- Dimensions filled: Core 30 of 30; Extended 26 of 68. Deep rows: M5, F2, W5, G1, G2, P4, S2, R2, X3, I5
- Counted dimensions: M5, F1, F2, G1, G2, G5, P1, S1, S2, F3, F4, F7, W2, I5, X4, T8, counted by script (`count.py`, `detail.py`) over all of S1, 2,873 words, 130 sentences, 38 paragraphs (v1 used the build text only: 2,284 words, 106 sentences, 31 paragraphs). P2, A1 and A5 counted by hand over the same text.
- Dimensions marked Unknown and why: none of the Core rows. Not filled: V3 Emphasis and the bold part of Part 5 (fonts not carried by extraction); F8 (needs 5,000 words); R6 (not counted); all rows needing a second piece are filled at Partial from the one piece.
- Inferences made without direct evidence: that contractions follow actors (F2) and that open compound modifiers are a habit (M8) rest on 7 and 3 instances. The "about once per 300 / 500 words" rates in F2, W1 and S2 are the sample's own counts turned into a rate.
- Samples agree with each other? One sample. Its parts differ as recorded in Part 4; the profile follows the design sections as the default.
- Writer-versus-topic checks: none possible. Topic and Mixed rows (W7, G6, A1, S11, V4, W4, G5, P1, T1) may reflect the genre as much as the writer.
- What more evidence would add most: the writer's forum posts and emails on other subjects, to separate writer from topic, settle F2 and W1, and fill X1–X3 from more than one complete piece.
- Optimization record:
	- Round 1 (2026-12-06; separate agent; three passages, 589 words). Close: words, median sentence length, semicolons, em dashes, parentheses, I, hedges, boosters, be-verbs, nominalizations, pronoun and prepositional openers. Not close: number of sentences (31 against 24), mean length (19.2 against 24.5), share over 30 words (9.7% against 33.3%), share under 8 words, commas, colons, we, passive, subject openers (58% against 33%), subordinate openers (10% against 29%).
		- G1 — old: "Let roughly one sentence in six run past 30 words, never past about 40." New: keep a step with its condition, method and consequence in one sentence, even at 30 to 40 words; at least one in six past 30. Reason: the rewrite split steps into short sentences.
		- G2 — old: "Start about one in seven with a condition"; "We" only at a design step. New: a condition or prior event leads the sentence, at least one in seven; "We" only where the author proposes, defines or begins an analysis. Reason: the rewrite moved conditions to the end and used "We make" for a system rule.
		- P1 — added to the rule: more than four points are joined into longer sentences, not more sentences. Reason: a six-sentence paragraph in the rewrite.
		- P4 — old: "Never write more than two sentences over 25 words in a row." New: long sentences may follow one another when each carries a full step; flat short statements no more often than once per two or three paragraphs. Reason: the limit pushed the rewrite to split sentences, and the held-back text itself has longer runs.
		- F3 — old: "Avoid may and might." New: "may" only as the hedge of S1; never "might". Reason: the rewriting agent reported a conflict with S1.
		- Not adjusted: colons, we, commas and passive in the rewrite are within 20% of the build-text values; the held-back passages differ from the build text on these.
	- Round 2 (2026-12-06; a second separate agent; same passages). Close: words, number of sentences (26 against 24), median and mean length (23.5 and 23.3 against 24.0 and 24.5), share over 30 words (26.9% against 33.3%), share under 8, spread, commas, colons, semicolons, hedges (same three words as the original), boosters, be-verbs, subordinate and pronoun openers. Not close: we (0 against 1.7 per 1,000), passive (34.6% against 45.8%), nominalizations (45.5 against 57.2), subject openers (53.8% against 33.3%), prepositional openers (0 against 12.5%), contractions (1 against 3).
		- No rule adjusted. On passive, nominalizations and subject openers the rewrite sits within 20% of the build-text values (33.0%, 43.3, 50.9%); it follows the profile, and the three held-back sections differ from the rest of the paper. Changing the rules would fit the profile to those sections.
		- Stopped after round 2: the sentence-level Core dimensions converged; the remaining gaps were settled by folding the test text in (v2), not by tuning.
	- Converged: G1, P4 (sentence count and lengths), M5, S1, S2, W8, G2 for conditional openers. Did not converge: G5, G4, G2 for subject and prepositional openers, F1, F2.
	- Strength of the check: weak to moderate. One sample; the paper is widely known and both rewriting agents reported recalling its wording; the notes fix the content closely.
	- Rules both agents reported as unclear, changed at fold-in: S1 had no wording for an expectation or a probability (now "should", "ought to", "probably"); A5 and M3 had no rule for arithmetic inside a sentence (now stated); F2's rate did not say it applies over a whole piece (now stated); R2 gave no way to choose a marker (now stated). Still open: P1 against G1 when one step needs more than about 45 words; how to name a new human role (W5).
- Revision history: 2026-12-06 — v1 built from the S1 build text. 2026-12-06 — v2: five rules sharpened in round 1 of the reconstruction test; sections 6–8 folded in, all counted values recomputed over the whole paper; M1 added; S1, A5, M3, R2 and G1 rules extended from the folded-in text.
