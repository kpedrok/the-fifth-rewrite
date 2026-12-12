# Paper

**[Read the exact two-page PDF submitted to the hackathon](../submission/The-Fifth-Rewrite-Final.pdf)** · [Trace the claims to the data](../submission/README.md)

The submitted PDF links to [a fixed revision of the evidence](https://github.com/kpedrok/the-fifth-rewrite/tree/790120c96716a22b398278a2172fc082737047ee/experiments). The same archive remains in [experiments](../experiments/).

The [PDF in this folder](The-Fifth-Rewrite.pdf) accompanies the v1.1 recording kit. It adds descriptive counts for matched pairs and separates the two comparisons on page 2. Both versions use the same data.

The [original manuscript](archive/Original.pdf) is preserved for comparison. This is also the version in the [original evidence archive](../experiments/the-fifth-rewrite-evidence.zip).

## Rebuild the v1.1 kit paper

Use the [build dependencies](../video/README.md#build-from-source), then run `make paper` from the repository root. It writes `build/paper/The-Fifth-Rewrite.pdf` and leaves the published PDF unchanged.

[build.py](build.py) holds the manuscript and layout. The helping counts in the second table come from [summary.json](../experiments/sentence-swap/summary.json). The narrative describes this fixed dataset. Recheck the prose and tables before using a different dataset.
