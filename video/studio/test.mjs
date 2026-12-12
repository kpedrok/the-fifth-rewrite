// Exercise the recorder's actual export functions without microphone access.
import { strict as assert } from "node:assert";
import { readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { Script } from "node:vm";

const html = readFileSync("dist/Recording-Studio.html", "utf8");
const source = html.split("<script>").at(-1).split("</script>")[0];
new Script(source); // Syntax check the complete browser program.
const { movie, makePCM, makeWav, normalized, cfg, cues, N, RATE } = new Script(
  source.split("// UI")[0] + "\n;({movie,makePCM,makeWav,normalized,cfg,cues,N,RATE})",
).runInNewContext({ atob, Blob });
function load(id) {
  return Buffer.from(
    html
      .split('id="' + id + '">')[1]
      .split("</script>")[0]
      .trim(),
    "base64",
  );
}
const film = load("film");
assert(film.equals(readFileSync("dist/The-Fifth-Rewrite.mp4")));
assert(load("music").equals(readFileSync("build/video/music.mp3")));
assert(load("demo").equals(readFileSync("build/video/rehearsal.mp3")));
assert.equal(
  cues.map((c) => c[1]).join(" "),
  readFileSync("video/Narration.txt", "utf8").trim().replace(/\s+/g, " "),
);
const samples = new Float32Array(N);
assert.throws(() => normalized(samples), /Very little speech/);
for (let i = RATE; i < 164 * RATE; i++)
  samples[i] = 0.07 * Math.sin((2 * Math.PI * 440 * i) / RATE);
const pcm = makePCM(normalized(samples), null, 0);
const wav = Buffer.from(await makeWav(pcm).arrayBuffer());
assert(wav.subarray(44).equals(Buffer.from(pcm)));
const output = Buffer.from(movie(film, pcm, cfg));
// With a silent replacement track the file must match FFmpeg's MOV template.
assert(
  Buffer.from(movie(film, new Uint8Array(2 * N), cfg)).equals(
    readFileSync("build/video/template.mov"),
  ),
);
const audio = execFileSync(
  "ffmpeg",
  ["-v", "error", "-xerror", "-i", "pipe:0", "-vn", "-c:a", "copy", "-f", "s16le", "pipe:1"],
  { input: output, maxBuffer: 24 * 1024 * 1024 },
);
assert(audio.equals(Buffer.from(pcm)));
console.log("All prompts, three embedded media files, MOV and WAV exports verified.");
