# The Fifth Rewrite · Live presentation

Open **The-Fifth-Rewrite-Live.html** in a recent Chrome or Edge window. The 17 scenes have an 8 minute 35 second speaking plan, leaving time for a show of hands and audience interaction. Everything runs offline from one file. The choices are demonstrations and never change the archived results.

[Submitted paper](../submission/The-Fifth-Rewrite-Final.pdf) · [Walk through the evidence](../submission/README.md) · [Questions with source links](../submission/questions.md) · [Speaker script](notes.json)

## Present

On a second display, use **S** to open a separate speaker window before sharing the slides. Move that window to your private screen. **N** puts the notes on the audience screen, which is useful for rehearsing alone. Allow the speaker window if your browser blocks pop-ups.

| Key | Action |
| --- | --- |
| F | Enter or leave full screen |
| ← / → or Page Up / Page Down | Move between scenes in either window |
| M | Open the scene list or restart with fresh controls |
| Home / End | Jump to the opening or closing scene |
| P | Inspect prompts, model settings and replies. Clear the search box to search all call tags. |
| T | Show the baselines and the 12 original stranger replies. Select a letter to open the exact call. |
| Q | Search 23 anticipated questions or save the submitted PDF |
| Esc | Close the current panel |

## Walk through the experiment

| Scenes | What to show |
| --- | --- |
| 1–5 | Ask whether the room would help. Press **A** or **B**. Show the six rules, switch one choice to reach five points, then open the writer’s prompt. |
| 6–9 | Explain the paired schedules and common reader target. Show the inconclusive result across all 32 pairs before selecting the unusual case. The camp tiles show each pair’s counts. |
| 10–12 | Trace the hearts. Both camps helped in every encounter. First compare the twins’ final texts, then compare two drafts of the five-point camp. Both comparisons use the same four gathering replies. |
| 13–15 | Swap the sentences. Explain why the joint prediction missed. Keep the later sentence fixed and compare 44/50 with 1/50. Switch readers and groups. Every count opens the corresponding 50 saved calls. |
| 16–17 | Show the unseen court test and its zero-departure baseline. Close with the recommendation to test the complete rewritten instructions on a fresh reader. |

The three original logs contain 11,040 calls. The viewer decompresses them locally on first use. Browsers without gzip stream support can still display the 52 featured records. Search results list up to 150 matches at once, plus the active tag if needed. Narrow the search or use the [command-line lookup](../analysis/README.md#find-a-call). The [archive provenance](../experiments/README.md#provenance) describes the collection script discrepancy.

## Rebuild the standalone HTML

Run these commands at the repository root with Python 3.12, npm and Make. The first three commands install dependencies. The build replays the evidence offline and writes `dist/The-Fifth-Rewrite-Live.html`. Opening the finished file needs no server or packages. The live talk is separate from the submitted film.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm ci --ignore-scripts
make PYTHON=.venv/bin/python presentation
```

The [builder](build.py) combines the [scenes](template.html), [styles](style.css), [controls](show.js), [script](notes.json), original film art, embedded fonts and licenses, paper, review questions, evidence tables and compressed logs.

### Optional browser check

[check.py](check.py) opens the file in an offline Chromium context, checks the audience and speaker controls, verifies the PDF bytes and original replies, then compares all 16 sentence-swap conditions with the saved letters. If Chromium is already installed, set `CHROMIUM` to its executable path and skip the browser installation step.

```sh
.venv/bin/python -m pip install playwright
.venv/bin/python -m playwright install chromium
.venv/bin/python presentation/check.py
```
