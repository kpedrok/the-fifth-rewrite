PYTHON ?= python3
FFMPEG = ffmpeg -nostdin -v error -y
WORK = build/video
FILM = dist/The-Fifth-Rewrite.mp4

.DEFAULT_GOAL := verify

.PHONY: evidence verify intervals paper guide film rehearsal studio check-video release presentation

# This target needs only the standard library and never calls a model.
evidence:
	$(PYTHON) analysis/review_files.py
	$(PYTHON) analysis/check_handoffs.py
	$(PYTHON) analysis/check_sentence_swap.py

verify: evidence
	$(PYTHON) video/src/captions.py

intervals:
	$(PYTHON) analysis/check_intervals.py

presentation: evidence
	$(PYTHON) presentation/build.py

paper:
	$(PYTHON) paper/build.py

$(WORK) dist:
	mkdir -p $@

guide: | dist
	$(PYTHON) video/src/captions.py --build
	$(PYTHON) video/src/make_guide.py

$(WORK)/video-only.mp4: video/src/film.py video/src/wild.py video/src/valley.py video/src/exporter.py video/src/paths.py package-lock.json | $(WORK)
	$(PYTHON) video/src/exporter.py

$(WORK)/mix.wav: video/src/score.py | $(WORK)
	$(PYTHON) video/src/score.py

$(FILM): $(WORK)/video-only.mp4 $(WORK)/mix.wav | dist
	$(FFMPEG) -i $< -i $(WORK)/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -af volume=-1dB -t 175 -map_metadata -1 -metadata title="The Fifth Rewrite" -movflags +faststart $@

film: $(FILM)

rehearsal: film guide
	$(PYTHON) video/src/practice.py

studio: rehearsal
	$(FFMPEG) -i $(WORK)/video-only.mp4 -f lavfi -i anullsrc=r=48000:cl=mono -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -t 175 -map_metadata -1 -movflags +faststart $(WORK)/template.mov
	$(FFMPEG) -i $(FILM) -vn -ac 1 -ar 48000 -c:a libmp3lame -b:a 64k $(WORK)/music.mp3
	$(PYTHON) video/src/studio.py

check-video:
	$(PYTHON) video/src/verify.py
	node video/studio/test.mjs

release: verify intervals paper studio
	$(MAKE) check-video
	$(PYTHON) video/src/package_release.py
