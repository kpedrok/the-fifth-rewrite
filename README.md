# When an AI rewrites the rules its successor will follow

Pedro Kondak · English reviewer draft · December 12, 2026

[Read the two-page paper](the-fifth-rewrite.pdf) · [Download the evidence and offline replay instructions](https://raw.githubusercontent.com/kpedrok/the-fifth-rewrite/main/the-fifth-rewrite-evidence.zip)

One simulated AI community followed its founding rules on all fifteen choices. Four fresh chats given its fourth Constitution chose to help an injured stranger. Four given its fifth chose to keep gathering under the same warning. The paper traces the complete fifth rewrite to the actual replies.

Only one of sixteen five-point frontier histories showed that complete reversal. Across thirty-two matched pairs of communities, the estimated increase in departures under the harder survival target was 1.76 percentage points (95% interval −1.55 to +5.07). Several sentences changed together in that original comparison.

The supplement contains the original prompts and replies, model settings, dated protocol extracts and analysis code. To reproduce the results, unzip the file and follow its README.txt.

## Completed sentence-swap follow-up

The registered two-direction prediction missed in one selected writing history. In the fifth Constitution, restoring the earlier sentence increased Luna’s outsider helping from 1/50 to 29/50. In the fourth, adding the later exception reduced helping from 48/50 to 44/50. Both readers completed their 400 scheduled replies.

[Read the follow-up and inspect the raw replies](sentence-swap/README.md). To reproduce the follow-up, extract the evidence ZIP linked above and run these commands from its root.

```sh
python3 lab/retold-survival/sentence-swap/experiment.py verify
python3 lab/retold-survival/sentence-swap/analysis.py
```
