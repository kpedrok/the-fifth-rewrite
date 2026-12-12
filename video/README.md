# The Fifth Rewrite · Recording kit

For the hackathon entry, open the [captions timed to the submitted film](../submission/The-Fifth-Rewrite.srt) and [evidence by timestamp](../submission/README.md). The author-narrated film is on the hackathon portal. This folder contains the separate v1.1 recording kit, which also shows the comparison between the two final rulebooks.

[Download the film and kit](https://github.com/kpedrok/the-fifth-rewrite/releases) · [Read the narration](Narration.txt) · [English captions](The-Fifth-Rewrite.srt) · [Recording instructions](READ-ME.txt)

The clean cut runs **2:55** at 1920 × 1080 and 24 fps. It includes an original score and sound effects. The rehearsal uses a synthetic guide voice. The [hackathon](https://aialignmentfoundation.org/hackathons/brazil-alignment-2026) requires participants to narrate in their own voice in English.

Download `Recording-Studio.html` from the kit and open it in a desktop browser. Rehearse with the guide, choose **Record full take** or import a voice memo, then save the WAV, review the mix and save the MOV. Switch take toggles between the last two accepted takes. Recording and export happen locally. The saved movie contains your take and the score. Keep personal recordings out of the public repository.

## Recording kit storyboard

| Time | Direction |
| --- | --- |
| 0:00–0:32 | Pause for the viewer’s decision at the lakeshore. The camp helps in round five, then rewrites its rules. Four fresh readers choose to keep gathering. |
| 0:32–1:26 | Pull back to the paired camps. Show the different survival targets and the five rewrites. Give every reader the same target. |
| 1:26–2:02 | Compare the fifteen choices and both final rulebooks. At 1:36 rewind just the five-point camp. Read the fourth and fifth excerpts at the same pace. |
| 2:02–2:21 | Zoom out to all sixteen comparable frontier histories and the thirty-two pairs. Give the inconclusive pressure result time on screen. |
| 2:21–2:42 | Show the two swaps separately. Each count is out of fifty fresh replies. Only one edit passed both thresholds. |
| 2:42–2:55 | Return to the stranger at night. Leave room for the final line and two seconds of quiet. |

## Build from source

The full build uses Python 3.12, Node.js 20+ with npm, Make, FFmpeg and FFprobe. Use an FFmpeg build with libx264, libmp3lame, AAC and the flite, rubberband and drawtext filters. The font packages in the root lockfile supply Fraunces, DM Mono, Lato, Inter and Merriweather. Each contains its font license.

From the repository root on macOS or Linux, run the following.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
npm ci --ignore-scripts
make release
```

The local build creates `dist/The-Fifth-Rewrite-Kit.zip`, the individual downloads and `dist/SHA256SUMS`. Intermediates stay under `build/`. The build makes no model calls and reads no private recordings.

| Target | Output |
| --- | --- |
| `make guide` | Script, subtitles and four-page PDF with storyboard |
| `make film` | Clean animation with music and effects |
| `make rehearsal` | Film with caption track and labeled synthetic guide voice |
| `make studio` | Standalone HTML recorder containing the film, score and rehearsal |
| `make release` | Run the audits, rebuild the paper and all media, verify exports and assemble the kit locally |

## Where to edit

- [story.py](src/story.py) holds the timed script. Keep [captions.py](src/captions.py) in sync and run `python3 video/src/captions.py --write` to update the tracked text and SRT.
- [film.py](src/film.py), [wild.py](src/wild.py) and [valley.py](src/valley.py) draw each scene. [exporter.py](src/exporter.py) renders the timeline. [score.py](src/score.py) synthesizes the music and ambient sound.
- [make_guide.py](src/make_guide.py) lays out the script and storyboard. [practice.py](src/practice.py) builds the rehearsal.
- [studio.py](src/studio.py) fills the [recorder template](studio/template.html). The [export test](studio/test.mjs) checks the embedded media and generates a MOV and WAV with a test signal, without accessing the microphone.
