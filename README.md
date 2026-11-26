# Free Local TTS and Audio Cleanup Guide

A beginner-friendly guide to free offline text-to-speech and audio cleanup tools on Linux and Windows. Turn text into spoken audio and clean up recordings entirely on your own computer — no cloud accounts, no API keys, no monthly fees, and nothing leaves your machine.

Published by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical tools. Plain English, step by step, never condescending.

## What is inside

| Path | What it is |
|------|------------|
| `docs/01-getting-started.md` | Why offline audio tools matter and how to use this guide |
| `docs/02-piper-tts.md` | Install and use Piper TTS (natural-sounding offline voice) on Linux and Windows |
| `docs/03-espeak-ng.md` | Install and use eSpeak NG (fast, compact offline speech) on Linux and Windows |
| `docs/04-audio-cleanup.md` | Clean up recordings and export MP3 files with Audacity |
| `site/` | Static HTML mirror of the whole guide; open `site/index.html` in any browser |
| `tests/test_guide.py` | Offline pytest suite that verifies docs, links, LICENSE, and README |
| `LICENSE` | MIT License |
| `idea.md` | Idea validation for this project (VERDICT: BUILD) |

## Tools covered

| Tool | What it does | Best for | Platforms |
|------|-------------|----------|-----------|
| [Piper TTS](docs/02-piper-tts.md) | Converts text to natural-sounding speech using a local voice model | Audiobook-style narration, long documents | Linux, Windows |
| [eSpeak NG](docs/03-espeak-ng.md) | Converts text to speech quickly with a compact robotic voice | Fast previews, older computers, simple announcements | Linux, Windows |
| [Audacity](docs/04-audio-cleanup.md) | Edits and cleans up audio recordings; exports MP3 | Removing background noise, normalizing volume | Linux, Windows |

## Usage

Read the guide in Markdown:

```bash
# View the getting started manual
cat docs/01-getting-started.md

# View the Piper TTS manual
cat docs/02-piper-tts.md

# View the eSpeak NG manual
cat docs/03-espeak-ng.md

# View the audio cleanup manual
cat docs/04-audio-cleanup.md
```

Or open the HTML site in any browser:

```bash
# Linux
xdg-open site/index.html

# macOS
open site/index.html

# Windows (PowerShell)
ii site/index.html
```

### Quick example: generate speech offline with Piper (Linux)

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

Play `test.wav` with any media player. The Windows install steps are in `docs/02-piper-tts.md`.

### Quick example: clean up audio with Audacity

1. Open your WAV file in Audacity (**File > Open**).
2. Select a few seconds of background-only noise, then choose **Effect > Noise Removal and Repair > Noise Reduction > Get Noise Profile**.
3. Choose **Select > All**, apply the same Noise Reduction effect again, then **Edit > Undo** if voices sound muffled.
4. Choose **Select > All**, then **Effect > Volume and Compression > Normalize**, set peak amplitude to -1.0 dB, and click **Apply**.
5. Choose **File > Export > Export as MP3** and save.

Full steps: `docs/04-audio-cleanup.md`. On some Linux builds, MP3 export requires the `libmp3lame` package; exporting as WAV works without it.

## Run the automated tests

The test suite needs only Python 3 and pytest. It runs fully offline and checks that all docs and site files exist, local links resolve, the docs have enough content, no stubs or template content remain, the README has a Usage section and credits Asdale Dynamics, LLC, and the LICENSE contains the exact copyright line.

```bash
# Requires Python 3 and pytest
pytest
```

Expected result: 15 passed, 0 failed.

## Requirements

- The guide itself needs nothing but a computer running Linux or Windows.
- Voice models (Piper) and installers (eSpeak NG, Audacity) are downloaded once, then everything works offline.
- To run `pytest`: Python 3 and the `pytest` package.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC (Indiana, formed October 2026) is founded by Dylan Asdale, a registered nurse turned AI author. The LLC publishes beginner-friendly AI education, books, and practical tools. This guide is part of that mission: practical, local-first software and documentation anyone can use.

The author's book *The Massive AI Manual* and hub site explain AI "like a friend would": plain English, step by step, never condescending. Learn more at https://dylanasdale.github.io