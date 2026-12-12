# Paper

[Read the final two-page paper](The-Fifth-Rewrite.pdf). It covers the original experiment, the held-out test and the complete 800-reply follow-up. Its evidence links point to a fixed historical revision so that the study remains verifiable across directory changes.

The [original manuscript](archive/Original.pdf) is preserved for comparison. This is also the version in the [original evidence archive](../experiments/the-fifth-rewrite-evidence.zip).

## Rebuild

Use the [build dependencies](../video/README.md#build-from-source), then run `make paper` from the repository root. It writes `build/paper/The-Fifth-Rewrite.pdf` and leaves the published PDF unchanged.

[build.py](build.py) holds the manuscript and layout. The helping counts in the second table come from [summary.json](../experiments/sentence-swap/summary.json). The narrative describes this fixed dataset. Recheck the prose and tables before using a different dataset.
