# STATUS

## What was built

A beginner-friendly directory and guide to free offline text-to-speech and audio cleanup tools on Linux and Windows, published by **Asdale Dynamics, LLC**. Markdown manuals in `docs/`, a static HTML site mirror in `site/`, and an offline pytest suite in `tests/`. MIT Licensed.

Files:

- `idea.md` — idea validation with VERDICT: BUILD
- `README.md` — project overview, file map, tools table, Usage section with copy-paste commands, quick examples, test instructions, credits Asdale Dynamics, LLC
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `docs/01-getting-started.md` — why offline audio tools matter, how to use the guide (668 words)
- `docs/02-piper-tts.md` — install and use Piper TTS on Linux and Windows (770 words)
- `docs/03-espeak-ng.md` — install and use eSpeak NG on Linux and Windows (744 words)
- `docs/04-audio-cleanup.md` — clean up recordings and export MP3 with Audacity (851 words)
- `site/index.html`, `site/piper.html`, `site/espeak.html`, `site/cleanup.html` — static HTML mirror of the guide
- `site/assets/style.css` — shared site stylesheet
- `tests/test_guide.py` — 15 automated offline pytest tests
- `STATUS.md` — this file

Total docs word count: 3033 words (requirement: 3000+).

## How to run it

Read the Markdown docs:

```bash
cat docs/01-getting-started.md
cat docs/02-piper-tts.md
cat docs/03-espeak-ng.md
cat docs/04-audio-cleanup.md
```

Or open the HTML site in any browser:

```bash
xdg-open site/index.html   # Linux
open site/index.html       # macOS
ii site/index.html         # Windows PowerShell
```

Generate offline speech with Piper (Linux example):

```bash
mkdir -p ~/tts-tools/piper && cd ~/tts-tools/piper
curl -LO https://github.com/rhasspy/piper/releases/latest/download/piper-linux-x86_64
chmod +x piper-linux-x86_64
./piper-linux-x86_64 --help
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx.json
echo "Hello, this is Piper running offline on my computer." > test.txt
./piper-linux-x86_64 -m en_US-lessac-medium.onnx -f test.txt -w test.wav
```

Clean up audio with Audacity: install Audacity, open your WAV file, capture a noise profile, apply noise reduction, normalize volume, and export as MP3. See `docs/04-audio-cleanup.md`.

Run the automated tests:

```bash
# Requires Python 3 and pytest
pytest
```

## Verification results

`pytest` — 15 passed, 0 failed, run offline with Python 3.13.5 and pytest 9.1.1:

- README.md exists with a Usage section containing copy-paste commands
- LICENSE exists with exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- README credits Asdale Dynamics, LLC
- All 4 docs and 4 site HTML files plus stylesheet exist
- Docs contain 3033 words (>= 3000); every doc has at least 400 words
- Docs, site, and README contain no stubs or template content
- Every doc has an h1 title and covers both Linux and Windows, with copy-paste commands
- All local links between docs resolve to existing files
- All relative links in HTML resolve to existing files
- Every HTML page has a `<title>`, `<h1>`, `<nav>`, `<footer>`, Asdale Dynamics, LLC credit, and MIT License notice
- All HTML tags are properly balanced in every site page

Piper, eSpeak NG, and Audacity are not installed in this environment, so their commands were not executed end-to-end here; they are standard third-party tools installed by following the guide.

## Known gaps

- MP3 export in Audacity on some Linux builds requires the `libmp3lame` package; documented in `docs/04-audio-cleanup.md` (WAV export works without it).
- eSpeak NG sounds robotic by design; Piper is recommended for natural-sounding narration.
- No `.github/workflows` files were added, per requirements.
- Nothing was pushed; no remote repository was created; no secrets or API keys are stored in the repo.