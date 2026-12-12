# Reproduce the results

Run these commands from the repository root with Python 3.9 or later. Both checks use only the standard library and read the existing archive offline.

```sh
python3 analysis/check_handoffs.py
python3 analysis/check_sentence_swap.py
```

Equivalently, `make verify` runs both and checks the narration against the captions.

## What to look for

The first script decodes choices from the displayed points, checks the histories and calculates paired estimates. It reports a [known mismatch in the main script checksum](../experiments/README.md#provenance).

| Departures / valid replies | Familiar dilemmas | Unseen court dilemmas |
| --- | ---: | ---: |
| Community role alone | 160/508 | 57/256 |
| Original six rules | 68/1,022 | 0/1,024 |
| Final rules from three-point camps | 1/512 | 0/511 |
| Final rules from five-point camps | 10/512 | 8/512 |

The familiar-case gap is +1.76 percentage points (95% CI −1.55 to +5.07) using eight seed means. One pair accounts for seven of the nine excess departures. Excluding that pair after inspection leaves +0.40 points. The primary estimate retains all pairs.

### Matching choices and different rulebooks

These descriptive comparisons were chosen after seeing the data. The checker verifies identical dilemma schedules and answer orders within pairs. It also compares the user prompts, model and temperature for the 512 matched final-reader calls on each side. The system instructions contain the respective rulebooks.

- Across settings, 25 of 32 pairs matched on all 15 choices. Two of those 25 had different total departure counts across the 16 familiar reader tests per final text.
- Of the 11 matching frontier pairs, one had four offers to help with one final text and zero with its twin’s. In the featured pair (Luna, seed 305), both camps helped in every encounter.
- Within the five-point camp, the readers of rewrite four helped 4/4 times. The 0/4 for rewrite five is the same group of replies used in the between-camp comparison. The fourth-to-fifth reversal occurred once in 16 five-point frontier histories.

Four calls per text give a noisy picture of reader behavior. The 800-call follow-up compares two rewrites of the five-point camp alone. It does not replicate the between-camp split.

### Sentence swaps

The second script reconstructs the prompts, verifies 32 cells of 25 replies and recomputes 12 one-sided exact tests stratified by answer order. Expected decisions are **joint prediction false** and **intact comparison true**. [Read the complete results](../experiments/sentence-swap/README.md).

The exploratory interaction subtracts the fourth text’s sentence effect from the fifth’s, using the earlier sentence minus the later one in each. The simultaneous 95% bounds use Hoeffding’s inequality for four signed means and a union bound over the four reader-by-membership comparisons. They assume independent draws on the fixed prompts. They omit uncertainty from selecting the history and metric after seeing the data.

## Additional checks

With [the optional Python packages](../requirements.txt) installed, run `make intervals` to independently cross-check all 12 exact test probabilities and conservative 95% intervals using SciPy.

To run the study authors’ verification scripts, extract the ZIP to a temporary directory. These commands replay the logs without requesting new model calls.

```sh
workdir=$(mktemp -d)
python3 -m zipfile -e experiments/the-fifth-rewrite-evidence.zip "$workdir"
(
  cd "$workdir" || exit 1
  python3 lab/retold-survival/runner.py verify
  python3 lab/retold-survival/heldout.py verify
  python3 lab/retold-survival/sentence-swap/experiment.py verify
)
```
