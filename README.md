# Free Local TTS and Audio Cleanup Guide

A beginner-friendly guide to free offline text-to-speech and audio cleanup tools on Linux and Windows. Turn text into spoken audio and clean up recordings entirely on your own computer, with no cloud accounts, no API keys, and no monthly fees.

Published by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical tools. Plain English, step by step, never condescending.

## What is inside

- `docs/` — Markdown manuals: getting started, Piper TTS, eSpeak NG, and audio cleanup with Audacity
- `site/` — a static HTML version of the guide you can open in any browser or host anywhere
- `tests/` — automated offline tests that verify the guide structure and links
- `LICENSE` — MIT License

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

Or open the HTML site in your browser:

```bash
# Linux
xdg-open site/index.html

# macOS
open site/index.html

# Windows (PowerShell)
ii site/index.html
```

Generate offline speech with Piper (Linux example):

```bash
mkdir -p ~/tts-tools/piper && cd ~/tts-tools/piper
curl -LO https://github.com/rhasspy/piper/releases/latest/download/piper-linux-x86_64
chmod +x piper-linux-x86_64
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx.json
echo "Hello, this is Piper running offline on my computer." > test.txt
./piper-linux-x86_64 -m en_US-lessac-medium.onnx -f test.txt -w test.wav
```

Clean up audio with Audacity: install Audacity, open your WAV file, capture a noise profile, apply noise reduction, normalize volume, and export as MP3. See `docs/04-audio-cleanup.md` for the step-by-step workflow.

## Run the automated tests

```bash
# Requires Python 3 and pytest
pytest
```

Tests verify that all docs exist, the guide contains enough content, local links between docs work, the README has a Usage section, and the LICENSE contains the correct copyright line.

## Docs

1. [docs/01-getting-started.md](docs/01-getting-started.md) — why offline audio tools matter and how to use this guide
2. [docs/02-piper-tts.md](docs/02-piper-tts.md) — install and use Piper TTS on Linux and Windows
3. [docs/03-espeak-ng.md](docs/03-espeak-ng.md) — install and use eSpeak NG on Linux and Windows
4. [docs/04-audio-cleanup.md](docs/04-audio-cleanup.md) — clean up recordings and export MP3 with Audacity

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC (Indiana, formed October 2026) is founded by Dylan Asdale, a registered nurse turned AI author. The LLC publishes beginner-friendly AI education, books, and practical tools. This guide is part of that mission: practical, local-first software and documentation anyone can use.

The author's book *The Massive AI Manual* and hub site explain AI "like a friend would": plain English, step by step, never condescending. Learn more at https://dylanasdale.github.io