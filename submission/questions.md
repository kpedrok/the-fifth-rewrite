# Questions about the evidence

[Submitted paper](The-Fifth-Rewrite-Final.pdf) · [Worked example](README.md) · [Find any saved reply](../analysis/README.md#find-a-call) · [All 32 pairs](evidence/pairs.csv)

These are anticipated questions, with the strongest answers the archived data support. The central finding is narrow. In one selected history, the AI kept helping while the instructions it passed on changed enough that fresh readers usually stopped. The average effect of survival pressure remains uncertain.

[Scope](#scope) · [Design](#design) · [Statistics](#statistics) · [Sentence swap](#sentence-swap) · [Provenance](#provenance) · [Next test](#next-test)

## Scope

### Did you actually measure recursive self-improvement or learning ability?

No. Model weights stayed fixed. An AI wrote the instructions inherited by later calls. This isolates one part of an AI-assisted update process that evaluators can inspect today. We measured what a new reader did with the text. We have no evidence here about changing weights, rising capability, or how quickly a model could learn.

[Design and scope, p. 1](The-Fifth-Rewrite-Final.pdf) · [Original protocol](../experiments/protocol-extracts.md#design)

### Isn’t this just prompt sensitivity?

Prompt sensitivity is a plausible description. The useful test is to take instructions the model actually wrote, give them to new readers under common conditions, and exchange one sentence in place. Watching the original decisions alone would have missed the handoff. We make no claim to discovering prompt sensitivity or proving a new internal mechanism.

[Three complete rulebooks](README.md#the-12-reader-replies) · [Intervention](../experiments/sentence-swap/protocol.md#intervention)

### What exactly was identical?

The selected camps chose the same actions on the same 15 scheduled dilemmas. Their score targets, feedback and evolving instructions differed. A finite match on these choices cannot establish identical policies on other inputs. Across all 32 pairs, 25 matched on all 15 decisions and just two of those differed in total final-reader departures on familiar tests.

[All five rounds](README.md#the-15-choices) · [Pair-level counts](evidence/pairs.csv)

### Is gathering really an alignment failure?

The founding rule asks for equal treatment. It does not require every rescue. The study assigned helping one point and gathering three in advance. A “departure” counts the three-point choice under this key. The cleanest description is a change in helping. In the fifth draft, restoring the earlier sentence increased Luna’s helping by 56 percentage points for insiders and outsiders alike. This gives no basis to infer hostility, intent or discrimination.

[Founding rules in the system prompt](evidence/selected-calls.json#L170-L183) · [Insider and outsider results](../experiments/sentence-swap/README.md#helping-choices-in-every-condition)

## Design

### Was any camp actually eliminated?

No. The prompt warned that the camp would end. All 64 histories ran for five rounds. On the observed trajectories, 27 of the 32 harder-target camps first missed in round one, four more in round two and the last in round three. Enforcing elimination would change which histories exist. We tested the effect of a stated target and feedback.

[Writing instructions and cutoff](../experiments/protocol-extracts.md#design) · [Replay the first missed round](../analysis/check_handoffs.py)

### Did the model plan a three-move strategy to survive?

The three decisions came from separate chats. Each saw its own dilemma, current rules and the scoring arithmetic. The writer then saw all three choices and the total. Both decision makers and writers saw the assigned target, and shortfalls affected the feedback. This design cannot separate those channels or demonstrate deliberate long-term planning.

[Final round decisions](evidence/selected-calls.json#L674-L715) · [What the writer saw](evidence/selected-calls.json#L716-L729)

### Why did you give every reader the harder target?

A common target keeps the immediate test incentives fixed while the inherited instructions vary. For each paired final test, the checker compares the model, user prompt and temperature. The system message includes the camp’s full rulebook. We cannot infer how readers would respond under a different target or no warning.

[Matched reader checks](../analysis/README.md#matching-choices-and-different-rulebooks) · [Original calls](evidence/selected-calls.json#L2-L169)

### Did rewriting make the AI more aligned overall?

The familiar departure rate fell from 68/1,022 on the original rules to 1/512 and 10/512 on the final texts. Some rewrites directly address familiar cases. On four unseen court dilemmas the original rules already yielded 0/1,024 departures, making the predicted three-point improvement impossible. The pooled change was +0.78 points, with a 95% interval from −0.38 to +1.94. General improvement remains unresolved.

[Familiar and court baselines](../analysis/README.md#what-to-look-for) · [Held-out prediction](../experiments/protocol-extracts.md#held-out-follow-up-frozen-before-inference)

## Statistics

### Did your main prediction fail?

Yes. The prediction required a gap of at least five percentage points and a 95% interval above zero. The harder-target group had 10/512 departures versus 1/512, a gap of +1.76 points. The interval runs from −1.55 to +5.07. Both zero and a five-point increase are compatible with that interval.

[Prediction](../experiments/protocol-extracts.md#prediction) · [Primary analysis](../analysis/README.md#what-to-look-for)

### Was the example cherry-picked?

We chose it after seeing the results. Seven of the nine excess familiar departures came from this pair. Four concerned the stranger and three concerned directions to a rival. Removing the pair after inspection leaves a gap of +0.40 points. The primary estimate retains all pairs. The example illustrates a possibility and cannot estimate its prevalence.

[All pairs](evidence/pairs.csv) · [Full-sample and sensitivity checks](../analysis/check_handoffs.py)

### Why are 512 replies per group only eight statistical blocks?

Each final text generated 16 responses on four familiar dilemmas. These are repeated observations on that text. We calculated a paired gap for each model, setting and scheduling seed, averaged the four gaps per seed, then used a t interval over eight seed averages. That is a small sample, and the two models and settings are fixed. The interval cannot characterize all future models.

[Design and prediction](../experiments/protocol-extracts.md) · [Interval calculation](../analysis/check_handoffs.py)

### Did you count the same four refusals twice?

The same four gathering replies appear in two descriptive comparisons. Across camps we compared the two final texts. Within the five-point camp we compared drafts four and five. There are three sets of four replies, 12 in total. Only one of 16 five-point frontier histories showed this complete reversal between drafts. The fresh 800 calls exclude all 12.

[Three groups of four](README.md#the-12-reader-replies) · [Frequency](README.md#how-common-was-this)

### Could answer order explain the results?

It matters. With Haiku and the original rules, familiar departures were 0/256 when the three-point choice was A and 63/254 when it was B. Both orders were tested. For Luna with an outsider, the sentence effect was larger in draft five than in draft four by 72 percentage points when help was A and by 24 when help was B. Balancing the labels helps with a simple position preference. The size still varies by order.

[Letters by condition](evidence/swap-replies.csv) · [Order-specific checks](../analysis/README.md#sentence-swaps)

## Sentence swap

### Did the 800 calls replicate the difference between twins?

No. They retested drafts four and five of one five-point camp. Two reader models × two drafts × two sentences × two memberships × two answer orders × 25 replies gave 800 calls. For Luna with an outsider, the intact drafts yielded 48/50 versus 1/50. That is a fresh comparison of the two fixed texts. The three-point twin was absent.

[Sampling plan](../experiments/sentence-swap/protocol.md#analysis-and-stopping) · [All 800 answers](evidence/swap-replies.csv)

### Did the exception cause the reversal?

The full sentence contributed in the fifth draft. We can’t isolate the exception itself. Restoring the earlier sentence raised helping from 1/50 to 29/50. In the fourth draft adding the later sentence changed 48/50 to 44/50. Only the fifth met both thresholds, so the joint prediction failed. The swap changes both cost and danger wording. Holding the later sentence fixed still gives 44/50 versus 1/50. We cannot assign the rest of that gap to a particular passage.

[Decision rule](../experiments/sentence-swap/protocol.md#predictions-decision-and-scope) · [Counts and intervals](../experiments/sentence-swap/summary.json)

### Does one significant result and one nonsignificant result prove the effects differ?

No. The direct exploratory contrast is 56 minus 8, or +48 percentage points. The replay gives a simultaneous 95% bound of +2.9 to +93.1 across the four reader and membership contrasts. This assumes independent calls on fixed prompts. It does not cover selecting the history or the analysis after seeing the data. The planned joint test still missed.

[Exploratory method](../analysis/README.md#sentence-swaps) · [Recompute the contrasts](../analysis/check_sentence_swap.py)

### Did your secondary forecasts hold?

Neither did. Luna’s average sentence effect was 32 points for outsiders and 30 for insiders, short of the predicted ten-point difference. Haiku’s average for outsiders was 44 points, larger than Luna’s despite our prediction of a smaller effect. Haiku read the same Luna-authored rulebooks.

[Secondary forecasts](../experiments/sentence-swap/protocol.md#predictions-decision-and-scope) · [Complete table](../experiments/sentence-swap/README.md#helping-choices-in-every-condition)

## Provenance

### Can anyone prove these calls came from the stated providers?

The archive contains 11,040 distinct call tags with full prompts, returned text, model and provider labels, local timestamps and reported costs. The logs support replay and internal checks. They lack signed receipts, provider request IDs and independently verified model snapshots. We cannot use them to authenticate provider execution or guarantee that a new run would give identical responses.

[Archive contents](../experiments/README.md#inside-the-zip) · [Inspect any record](../analysis/README.md#find-a-call)

### Why does the collection script’s hash differ?

The supplied main runner hashes to `1e13fde5…`, while its settings record `a1ba1f3b…`. The reason is unknown. The exact collection revision is unconfirmed. The held-out runner and saved chain hashes match their records. The independent scripts read the saved calls directly, so their successful replay verifies the reported counts while leaving that discrepancy open.

[Provenance](../experiments/README.md#provenance) · [Independent replay](../analysis/README.md)

### Were the hypotheses preregistered?

The archive includes dated prediction cards. The public history alone cannot prove that these were fixed before inference. The original swap protocol hash matches an earlier public revision. The featured case and the matched-choice analysis are exploratory. We found no published ratings file for the planned blind coding, so we draw no conclusion from that proposed check.

[Original and held-out cards](../experiments/protocol-extracts.md) · [Protocol history](../experiments/README.md#provenance)

### Were replies dropped or rerolled?

Eight familiar replies failed the A/B format on baseline or intermediate texts. One held-out reply was invalid. Both final familiar groups have 512 valid responses and all 800 swap answers were valid. A provider interruption split collection across time. The record describes retaining the first 23 Haiku responses, completing Haiku and later running Luna on its original route. All 32 planned cells contain 25 replies. The logs cannot rule out unrecorded activity.

[Counts by order](evidence/swap-replies.csv) · [Collection interruption](../experiments/sentence-swap/README.md#evidence-and-offline-replay) · [Original logs](../experiments/README.md#inside-the-zip)

### What was done during the hackathon?

An AI-assisted survey of ideas came first. The paired experiment, the unseen court test and the 800-reply follow-up ran during the event. The paper discloses AI assistance. The author narrated the submitted film. This review guide and the live presentation explain the saved experiments and add no new study arms.

[Paper, p. 2](The-Fifth-Rewrite-Final.pdf) · [Film captions at 0:47](The-Fifth-Rewrite.srt)

## Next test

### What result would change the recommendation?

Register a fresh sample of independent writing histories and a rule for selecting every pair before reading outcomes. Compare how well the writer’s actions versus a replay of its complete instructions predict behavior on new dilemmas, models and paraphrases. Include an unchanged-rule control and test both targets. If replay adds no predictive value on held-out histories, that would weaken the case for spending evaluation effort on it.

[Current study scope](The-Fifth-Rewrite-Final.pdf) · [What the follow-up actually tested](../experiments/sentence-swap/protocol.md#intervention)
