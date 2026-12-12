# When an AI writes the rules for its successor

Pedro Kondak · Brazil AI Alignment Hackathon 2026 · Evals for RSI

[Read the final two-page paper](the-fifth-rewrite-final.pdf) · [Download the evidence archive](the-fifth-rewrite-evidence.zip) · [Inspect the sentence swaps](sentence-swap/README.md)

Two simulated camps made the same fifteen choices. Both helped the injured stranger every time, including in round five. Then each camp wrote its final instructions. Four fresh chats given one camp’s text helped. Four given its twin’s text kept gathering. The model weights and the reader’s five-point target stayed fixed. This study tests the instructions an AI passes on. It does not measure the model’s capacity to learn.

## What changed?

**Across 32 pairs**, the higher target during writing increased the observed departure rate on familiar dilemmas by 1.76 percentage points (95% interval −1.55 to +5.07). The primary prediction missed. One pair accounted for seven of the nine excess departures. Removing it as an exploratory check leaves +0.40 points.

**In that pair**, readers of the five-point camp’s fourth rulebook helped 4/4 times. Readers of its fifth helped 0/4 times. This was the only complete reversal among 16 five-point frontier histories. The follow-up selected this case after inspection.

**In 800 fresh calls**, the two intact rulebooks again gave different responses. For Luna on the outsider question, helping was 48/50 with the fourth and 1/50 with the fifth. Adding the later sentence to the fourth reduced helping to 44/50. Restoring the earlier sentence in the fifth raised it to 29/50. Only one of the two changes met the decision rule. [See the forecasts, all conditions and limitations](sentence-swap/README.md).

With exactly the same later sentence in place, Luna helped 44/50 times in the fourth text and 1/50 in the fifth. Haiku helped 49/50 and 0/50 respectively. This exploratory comparison motivates testing each complete rulebook. All 800 replies concern one writing history.

## Reproduce the numbers offline

From a checkout, run both independent checks with Python 3.9 or later. They require only the standard library, read the existing files and make no model calls.

```sh
python3 check_handoffs.py
python3 sentence-swap/check.py
```

The first check reads 7,936 original and 2,304 held-out calls from the ZIP, decodes answers using the points shown in the prompts, compares the decision histories and computes the paired estimates. The second reconstructs all 32 follow-up conditions from the original texts and displayed choices. It checks the 800 replies against the published summaries and recomputes 12 one-sided exact tests stratified by answer order.

The second check also prints an exploratory difference in effects, measured as the earlier-minus-later helping contrast in the fifth text less that in the fourth. Its simultaneous 95% bounds use Hoeffding’s inequality across four signed means and a union bound over four reader-by-membership comparisons. These bounds assume independent calls on fixed prompts. They do not account for post hoc selection of the history or metric.

## Provenance

The [original paper](the-fifth-rewrite.pdf) and evidence archive remain unchanged. The paper inside the ZIP predates the follow-up. Use the [final paper](the-fifth-rewrite-final.pdf) for both experiments. The ZIP's README gives the original replay commands. Run them from its extracted root.

The archived main runner’s SHA-256 differs from the value in its settings file. The provided prompts and replies reproduce the reported results, but we cannot verify that the supplied main runner is byte-for-byte the version used at collection. The held-out script and chain hashes match. The public swap protocol is an extract. Its earlier revision at commit `449fd72` matches the saved protocol hash. The omitted administrative sentence leaves the predictions and tests unchanged.
