# The Fifth Rewrite

**When an AI writes the rules for its successor, what should we test?**

In 25 of 32 pairs, two AI camps made the same fifteen choices. In one pair selected after testing, both helped an injured stranger every time, including in round five. Four fresh chats reading one camp’s final rules helped the stranger. All four reading its twin’s rules kept gathering.

[Two-page paper](paper/The-Fifth-Rewrite.pdf) · [Film and recording kit](https://github.com/kpedrok/the-fifth-rewrite/releases) · [Evidence ZIP](experiments/the-fifth-rewrite-evidence.zip) · [Reproduce the results](analysis/README.md)

![A hiker stops to help an injured stranger beside a mountain lake.](video/camp.jpg)

## What the tests found

| Question | Result |
| --- | --- |
| Did the tougher survival target change later decisions? | Across 32 pairs, departures from the original rules rose by **1.76 percentage points** (95% CI −1.55 to +5.07). The result was inconclusive. |
| Did matching choices imply the same reader results? | Two of the 25 matching pairs differed in total violations on familiar tests. Only one of the 11 matching frontier pairs split 4/4 versus 0/4 on helping. |
| How often did the fourth-to-fifth rewrite completely reverse helping? | Once in 16 five-point frontier histories. We chose this example after inspecting the results. |
| Could the sentence about helping explain it? | In 800 fresh replies on that one history, only one of the two predicted edits passed. The surrounding instructions mattered too. |

**The same 0/4 appears twice.** First we compare two camps’ final texts, then the five-point camp’s fourth and fifth texts. The 800 new replies test only the second comparison. [Reproduce both counts](analysis/README.md#matching-choices-and-different-rulebooks).

For Luna on the outsider question, inserting the exception into rewrite four changed helping from 48/50 to 44/50. Restoring the earlier sentence in rewrite five changed it from 1/50 to 29/50. With the **same exception** in both texts, the counts were 44/50 and 1/50. [See all conditions and decision rules](experiments/sentence-swap/README.md).

The practical lesson is to test the complete instructions with fresh readers. We held model weights fixed. The experiment leaves changes in learning ability and generalization to new writers open.

## Explore the project

| Folder | Contents |
| --- | --- |
| [paper](paper/) | Final paper, original manuscript and PDF source |
| [experiments](experiments/) | Protocols, original evidence archive, prompts, replies and follow-up summaries |
| [analysis](analysis/) | Independent offline replay and statistical checks |
| [video](video/) | Script, captions, storyboard, animation, score and local recording studio |

Run the two independent audits and the script check with Python 3.9+ and Make. They need no API keys, external packages or network access.

```sh
make verify
```

The archived main runner differs from its recorded checksum. The saved calls reproduce the counts. See the [provenance notes](experiments/README.md) for details and the [build instructions](video/README.md) to recreate the media.

Pedro Kondak · Brazil AI Alignment Hackathon 2026 · Evals for RSI
