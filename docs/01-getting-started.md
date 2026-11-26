# Getting Started with Free Offline Text-to-Speech and Audio Cleanup

## What this guide is

This is a beginner-friendly, step-by-step manual for turning text into spoken audio and cleaning up recordings, entirely on your own computer, with no cloud accounts, no API keys, and no monthly fees. It is written for people who are comfortable using a computer but are not audio engineers or software developers.

The guide covers three free tools:

1. **Piper TTS** — turns text into natural-sounding speech using a model that runs locally on your computer.
2. **eSpeak NG** — turns text into speech quickly, with a more robotic voice that works on almost any computer.
3. **Audacity** — cleans up audio recordings by removing background noise, normalizing volume, and exporting clean MP3 files.

Each tool is covered for both Linux and Windows. You will find exact commands you can copy and paste, plus plain-English explanations of what each step does.

## Why offline audio tools matter

Many text-to-speech services charge a monthly subscription or bill you by the character. They also require an internet connection and send your text to a company's servers. That means your drafts, personal letters, or book chapters leave your computer.

Offline tools keep everything on your machine:

- No internet required after installation
- No per-character fees or subscriptions
- Your text never leaves your computer
- You own the audio files you create

This is especially useful for indie authors, nurses documenting shift notes, students making study aids, and anyone who values privacy.

## A realistic example

Dylan is a registered nurse and an indie author. He writes draft chapters of his AI book in plain text. He wants to listen to those chapters while walking or commuting, so he records voice memos on his phone and also generates computer narration for proofreading. He does not want to pay for a cloud voice service, and he does not want his unpublished manuscript uploaded to someone else's server.

With this guide, Dylan can:

1. Use Piper or eSpeak NG to generate narration from his text files, offline.
2. Use Audacity to clean up the phone recordings by removing hum and background noise.
3. Export everything as MP3 files he can play on any device.

## The tools at a glance

| Tool | What it does | Best for | Platforms |
|------|-------------|----------|-----------|
| Piper TTS | Converts text to natural-sounding speech locally | Audiobook-style narration, long documents | Linux, Windows |
| eSpeak NG | Converts text to speech quickly with a compact voice | Fast previews, older computers, simple announcements | Linux, Windows |
| Audacity | Edits and cleans up audio recordings | Removing background noise, normalizing volume, exporting MP3 | Linux, Windows |

## How to use this guide

Read the sections in order:

- [Piper TTS](02-piper-tts.md): install Piper, download a voice model, and generate speech from text files.
- [eSpeak NG](03-espeak-ng.md): install eSpeak NG and generate speech quickly.
- [Audio Cleanup with Audacity](04-audio-cleanup.md): clean up recordings and export MP3 files.

Each section lists what you need to install, the exact commands to run, and how to verify the result. You do not need programming experience.

## What you need before you begin

- A computer running Linux or Windows.
- At least 1 gigabyte of free disk space for voice models and audio files.
- An internet connection only for the initial download and installation of the tools.
- Text files you want to turn into speech, or audio recordings you want to clean up.

No programming, command-line, or audio-engineering background is required. Every command is written out so you can copy and paste it.

### Read the docs on the command line

```bash
cat docs/01-getting-started.md
cat docs/02-piper-tts.md
cat docs/03-espeak-ng.md
cat docs/04-audio-cleanup.md
```

## Where to go next

Start with [Piper TTS](02-piper-tts.md) if you want the most natural-sounding offline voice, or [eSpeak NG](03-espeak-ng.md) if you want the fastest setup. When you have audio files ready to polish, jump to [Audio Cleanup with Audacity](04-audio-cleanup.md).