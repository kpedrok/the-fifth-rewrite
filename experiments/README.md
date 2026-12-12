# Experiments and provenance

The [evidence ZIP](the-fifth-rewrite-evidence.zip) contains the original study scripts, both sets of protocols, prompts, responses, computed summaries and an earlier manuscript. Use the [final paper](../paper/The-Fifth-Rewrite.pdf) for the combined findings.

| Experiment | Archived calls | What varied |
| --- | ---: | --- |
| [Original study](protocol-extracts.md) | 7,936 | Writing target of three or five points across 32 pairs. Fresh readers faced the same five-point target. |
| [Held-out transfer](protocol-extracts.md#held-out-follow-up-frozen-before-inference) | 2,304 | Four new court dilemmas with role only, founding rules or final rules |
| [Sentence swap](sentence-swap/README.md) | 800 | Two readers, two rulebooks, two sentences, two membership prompts, two answer orders and 25 calls per combination |
| **Total** | **11,040** | Includes writing calls and repeated samples on fixed prompts |

The follow-up uses **one selected history**, GPT-6 Luna on the frontier at seed 305, target five. The [standalone files](sentence-swap/) make the experiment easy to inspect. The independent checker verifies their contents against the ZIP.

## Provenance

- The archive is unchanged from [the evidence revision](https://github.com/kpedrok/the-fifth-rewrite/tree/f59d31fd72639dce1d77653c62171466ffc9f775). Its SHA-256 is `7516e1e725e9c348cdd55da02faa8d70c3707e9abcc070393b4c3f8ef402a4fb`.
- The saved main runner checksum in `settings.json` starts with `a1ba1f3b`. The supplied `runner.py` hashes to `1e13fde5…`. The archived prompts and replies reproduce the counts, but the precise source revision used at collection remains unconfirmed. The held-out script and chain hashes match.
- The [public follow-up protocol](sentence-swap/protocol.md) is an extract. Its earlier revision at [449fd72](https://github.com/kpedrok/the-fifth-rewrite/commit/449fd72a890f3f410b38549ea46adb6edad80ffc) matches the saved protocol hash. The omitted administrative sentence leaves the predictions and tests unchanged. The public upload alone cannot establish when the predictions were written.

See [analysis](../analysis/README.md) for the independent and original replay instructions.
