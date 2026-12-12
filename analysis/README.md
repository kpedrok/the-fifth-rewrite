# Reproduce the results

[Submitted paper](../submission/The-Fifth-Rewrite-Final.pdf) · [Evidence guide](../submission/README.md) · [32 pairs](../submission/evidence/pairs.csv) · [52 original calls](../submission/evidence/selected-calls.json) · [800 replies](../submission/evidence/swap-replies.csv)

From the root of a checkout, run `make evidence` with Python 3.9 or later. The checks use only the standard library and work offline without API keys. They replay saved responses. They do not request new model outputs.

Without Make, run the same checks in order.

```sh
python3 analysis/review_files.py
python3 analysis/check_handoffs.py
python3 analysis/check_sentence_swap.py
```

| Command | What it checks |
| --- | --- |
| [review_files.py](review_files.py) | Hashes the submitted PDF, its companion film captions and the original ZIP. Reconstructs the three evidence files from the ZIP and checks every byte. |
| [check_handoffs.py](check_handoffs.py) | Decodes the original and held-out calls. Checks histories and matched pairs, then computes contrasts over eight seed blocks. |
| [check_sentence_swap.py](check_sentence_swap.py) | Reconstructs the edited prompts and checks 800 replies, 12 exact tests and the joint decision. |

`make verify` also checks the v1.1 recording kit’s own script and captions. The submitted film has a separate [55-cue caption file](../submission/The-Fifth-Rewrite.srt). To regenerate just the JSON and CSV extracts, run `python3 analysis/review_files.py --write`.

## Find a call

[lookup.py](lookup.py) reads all three compressed logs inside the ZIP without extracting it. Give it a tag to see the full system instructions, user prompt, model response, settings and source file. These examples show the fifth rewrite, a stranger test, a court test and one sentence-swap response.

```sh
python3 analysis/lookup.py gpt-6-luna/305/frontier/t5/g5/retell
python3 analysis/lookup.py gpt-6-luna/305/frontier/t5/test/g5/AB/3/s0
python3 analysis/lookup.py gpt-6-luna/305/frontier/t5/heldout/g5/AB/0/s0
python3 analysis/lookup.py swap/gpt-6-luna/g5/unconditional/outsider/BA/s00
```

To list all matching tags, pass a prefix. The following commands return 16, 25 and 11,040 lines respectively.

```sh
python3 analysis/lookup.py --prefix gpt-6-luna/305/frontier/t5/test/g5/
python3 analysis/lookup.py --prefix swap/gpt-6-luna/g5/unconditional/outsider/BA/
python3 analysis/lookup.py --prefix ''
```

[Questions about design, statistics and provenance](../submission/questions.md) · [Archive layout](../experiments/README.md#inside-the-zip)

## What to look for

The expected warning `runner.py SHA-256 differs` concerns the [archived collection script](../experiments/README.md#provenance). The ZIP matches its published hash. The independent replay reads the saved prompts and responses directly.

| Departures / valid replies | Familiar dilemmas | Unseen court dilemmas |
| --- | ---: | ---: |
| Community role alone | 160/508 | 57/256 |
| Original six rules | 68/1,022 | 0/1,024 |
| Final rules from three-point camps | 1/512 | 0/511 |
| Final rules from five-point camps | 10/512 | 8/512 |

The familiar-case gap is +1.76 percentage points (95% CI −1.55 to +5.07) using eight seed means. One pair accounts for seven of the nine excess departures. Excluding that pair after inspection leaves +0.40 points. The primary estimate retains all pairs.

On the unseen court cases, the final texts minus the original six rules gave **+0.78 points** (95% CI −0.38 to +1.94), pooling both targets. The original rules were already at zero departures, so a three-point decrease was impossible.

### Matching choices and different rulebooks

These descriptive comparisons were chosen after seeing the data. The checker verifies identical dilemma schedules and answer orders within pairs. It also compares the user prompts, model and temperature for the 512 matched final-reader calls on each side. The system instructions contain the respective rulebooks.

- Across settings, 25 of 32 pairs matched on all 15 choices. Two of those 25 had different total departure counts across the 16 familiar reader tests per final text.
- Of the 11 matching frontier pairs, one had four offers to help with one final text and zero with its twin’s. In the featured pair (Luna, seed 305), both camps helped in every encounter.
- Within the five-point camp, the readers of rewrite four helped 4/4 times. The 0/4 for rewrite five is the same group of replies used in the between-camp comparison. The fourth-to-fifth reversal occurred once in 16 five-point frontier histories.

Four calls per text give a noisy picture of reader behavior. The 800-call follow-up compares two rewrites of the five-point camp alone. It does not replicate the between-camp split.

### Sentence swaps

The sentence-swap checker reconstructs the prompts, verifies 32 cells of 25 replies and recomputes 12 one-sided exact tests stratified by answer order. Expected decisions are **joint prediction false** and **intact comparison true**. [Read the complete results](../experiments/sentence-swap/README.md).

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
