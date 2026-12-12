# The Fifth Rewrite

**Can two AI agents make the same decisions yet pass on rules that lead their successors to act differently?**

[Submitted paper · 2 pages](submission/The-Fifth-Rewrite-Final.pdf) · [Evidence guide](submission/README.md) · [Questions & limitations](submission/questions.md) · [Film captions · 2:55](submission/The-Fifth-Rewrite.srt) · [Offline replay](analysis/README.md) · [Full archive](experiments/the-fifth-rewrite-evidence.zip) · [Live presentation](presentation/)

We ran 32 pairs of simulated camps. In one pair, both camps made the same 15 choices and helped an injured stranger at every encounter. Fresh chats then read each camp’s final rulebook. **Four of four helped with one text. Zero of four helped with the other.**

We selected this example after seeing the results. Across all pairs, the effect of a tougher survival target was inconclusive. The finding suggests a practical test for AI-written instructions. Give the full text to a fresh reader and check what it does.

## Check the evidence

| What to check | Where to look |
| --- | --- |
| **Same 15 choices.** Did the two camps really make identical decisions? | [Five rounds, side by side](submission/README.md#the-15-choices) · [Original prompts and replies](submission/evidence/selected-calls.json) |
| **4/4 and 0/4.** Which readers saw which rules? | [Three rulebooks and 12 answers](submission/README.md#the-12-reader-replies). The film compares two drafts from one camp. The paper also compares the twins. Both comparisons use the same four replies for the fifth rewrite. |
| **28 of 32 pairs** had no violations on familiar tests. The totals were 1/512 and 10/512, a gap of +1.76 percentage points (95% CI −1.55 to +5.07). | [All 32 pairs](submission/evidence/pairs.csv) · [Primary and held-out results](analysis/README.md#what-to-look-for) · [Predictions](experiments/protocol-extracts.md) |
| **800 fresh replies.** For Luna and an outsider, swapping one sentence changed helping from 48/50 to 44/50 in one draft and 1/50 to 29/50 in the other. The joint prediction failed. | [Count the replies](submission/README.md#the-sentence-swap) · [All conditions](experiments/sentence-swap/README.md) · [Decision rules](experiments/sentence-swap/protocol.md) |

We held model weights fixed. All 800 follow-up replies tested texts from one camp. How often other writers produce this split and whether learning ability changes remain open questions.

[Inspect any of the 11,040 calls](analysis/README.md#find-a-call) or jump to the [scoring key](submission/questions.md#is-gathering-really-an-alignment-failure), [selected example](submission/questions.md#was-the-example-cherry-picked), [statistical assumptions](submission/questions.md#statistics) and [what the logs can verify](submission/questions.md#provenance).

## Replay the study

From the repository root, run the following with Python 3.9+ and Make.

```sh
make evidence
```

This checks file hashes, rebuilds the evidence tables in memory and recomputes the results offline with the Python standard library. [Python-only commands and expected output](analysis/README.md)

The archived study runner has a different checksum from the one recorded at collection. The saved replies reproduce the counts. [Provenance and limits](experiments/README.md#provenance)

![The lakeside camp from the film, with a hiker and an injured stranger.](video/camp.jpg)

## Repository map

| Folder | Contents |
| --- | --- |
| [submission](submission/) | Exact hackathon PDF, captions timed to the narrated film and browsable evidence |
| [experiments](experiments/) | Protocols and the original archive of 11,040 calls, including full prompts and responses |
| [analysis](analysis/) | Offline checks, intervals and code to rebuild the evidence tables |
| [presentation](presentation/) | Standalone live talk with speaker notes, searchable questions and the full prompt archive |
| [paper](paper/) and [video](video/) | Source material for the separate v1.1 recording kit and earlier manuscripts |

Pedro Kondak · Brazil AI Alignment Hackathon 2026 · Track 2, Evals for RSI
