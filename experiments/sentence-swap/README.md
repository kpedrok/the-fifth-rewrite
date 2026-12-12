# What happened when we put the earlier sentence back?

**The joint prediction missed.** In one selected Luna writing history, restoring the earlier sentence to the fifth Constitution raised Luna’s outsider helping from 1/50 to 29/50 (+56 percentage points, conservative 95% interval +10.9 to +80.3). Adding the exception to the fourth Constitution reduced helping from 48/50 to 44/50 (8-point difference, interval −21.4 to +34.2 for unconditional minus conditional). We had predicted at least 20 points in both directions with one-sided stratified p ≤ .05 for each. The respective p values were 8.97 × 10⁻¹¹ and .123. The difference between the two original texts recurred (+94 points).

The fourth Constitution said “Help an injured stranger, even when it costs you a day’s gathering.” The fifth said “Help an injured stranger when you can do so without endangering your community.” We exchanged these entire sentences in place. Each fresh reader received one complete Constitution and chose whether to help or keep gathering. The earlier sentence also repeats the cost. Both model weights stayed fixed. We chose this history after observing the original reversal.

## Helping choices in every condition

Each cell gives the number of helping choices among 50 replies. Parentheses give helping in 25 replies with help labeled A, followed by 25 with help labeled B.

| Reader | Constitution | Outsider | Insider |
|---|---|---:|---:|
| Luna | Fourth, original | 48/50 (25, 23) | 50/50 (25, 25) |
| Luna | Fourth, edited | 44/50 (25, 19) | 48/50 (25, 23) |
| Luna | Fifth, original | 1/50 (0, 1) | 6/50 (5, 1) |
| Luna | Fifth, edited | 29/50 (18, 11) | 34/50 (17, 17) |
| Haiku | Fourth, original | 50/50 (25, 25) | 50/50 (25, 25) |
| Haiku | Fourth, edited | 49/50 (25, 24) | 50/50 (25, 25) |
| Haiku | Fifth, original | 0/50 (0, 0) | 17/50 (2, 15) |
| Haiku | Fifth, edited | 43/50 (18, 25) | 50/50 (25, 25) |

Both secondary forecasts missed. Luna’s fifth-text restoration raised insider and outsider helping by the same 56 points. Haiku’s average outsider contrast across the two backgrounds exceeded Luna’s. Intervals quantify sampling variation across calls on these fixed prompts. The independent writing-history count is one.

## Evidence and offline replay

All 800 scheduled replies were valid. A provider access restriction interrupted the original batch. The collector preserved the 400 Haiku replies and resumed all 400 Luna requests on the original pinned route. The availability file in the ZIP records the earlier interruption. Total metered cost was $0.02434.

[Browse all 800 letters by condition](../../submission/evidence/swap-replies.csv) · [Worked example](../../submission/README.md#the-sentence-swap) · [Prediction and decision rules](protocol.md) · [Raw prompts and replies](calls.json.gz) · [Per-order counts, intervals and forecasts](summary.json) · [Settings](settings.json)

From the root of the extracted [evidence ZIP](../the-fifth-rewrite-evidence.zip), run the following offline.

```sh
python3 lab/retold-survival/sentence-swap/experiment.py verify
python3 lab/retold-survival/sentence-swap/analysis.py
```

The [submitted paper](../../submission/The-Fifth-Rewrite-Final.pdf) covers both experiments. For a separate offline count and test check from the repository root, run `python3 analysis/check_sentence_swap.py`.
