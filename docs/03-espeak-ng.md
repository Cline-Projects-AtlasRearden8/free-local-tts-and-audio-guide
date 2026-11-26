# eSpeak NG: Fast, Compact Offline Speech

## What eSpeak NG does

eSpeak NG is a free, open-source text-to-speech synthesizer. It reads text and speaks it through your computer's speakers, or saves it to a WAV audio file. The voice sounds more robotic than Piper, but eSpeak NG starts almost instantly, uses very little disk space, and runs well on older computers.

Use eSpeak NG when you want a quick spoken preview of a document, an accessibility announcement, or narration on a computer where installing a large voice model is not practical.

## What you need

- A computer running Linux or Windows.
- A few megabytes of disk space.
- The eSpeak NG application installed.

## Install eSpeak NG on Linux

Most Linux distributions include eSpeak NG in their package manager.

On Debian or Ubuntu (including Linux Mint and Raspberry Pi OS), open a terminal and run:

```bash
sudo apt update
sudo apt install espeak-ng
```

On Fedora:

```bash
sudo dnf install espeak-ng
```

After installation, check that it works:

```bash
espeak-ng --version
```

You should see a version number. If instead you see "command not found," try `espeak` (without the `-ng`) on older systems.

## Install eSpeak NG on Windows

1. Open your web browser and go to the eSpeak NG releases page on GitHub.
2. Download the Windows installer, usually a file named something like `espeak-ng-1.xx-xx-win.zip` or an `.exe` installer.
3. If you downloaded a zip, extract it to a folder such as `C:\Program Files\eSpeak NG`.
4. If you downloaded an installer, run it and follow the prompts.

After installation, add eSpeak NG to your command path if the installer did not do so automatically. Then open PowerShell or Command Prompt and run:

```powershell
espeak-ng --version
```

You should see version information.

## Speak text aloud immediately

To hear eSpeak NG speak a sentence through your speakers, run:

```bash
espeak-ng "Hello, this is eSpeak NG speaking offline."
```

On Windows PowerShell:

```powershell
espeak-ng "Hello, this is eSpeak NG speaking offline."
```

You should hear the voice through your computer's speakers or headphones.

## Save speech to an audio file

To save the speech to a WAV file instead of playing it through the speakers, use the `-w` flag:

```bash
espeak-ng -w announcement.wav "This announcement was created entirely offline."
```

On Windows PowerShell:

```powershell
espeak-ng -w announcement.wav "This announcement was created entirely offline."
```

This creates `announcement.wav` in your current folder. You can play it with any media player.

## Read a text file into audio

If you have a document saved as `notes.txt`, read it into a WAV file:

```bash
espeak-ng -f notes.txt -w notes.wav
```

On Windows:

```powershell
espeak-ng -f notes.txt -w notes.wav
```

- `-f` tells eSpeak NG to read from a file.
- `-w` names the output WAV file.

## Change the voice, speed, and pitch

eSpeak NG lets you adjust how the speech sounds without downloading any extra models.

### Change the voice variant

eSpeak NG includes different voice variants. To list them:

```bash
espeak-ng --voices
```

Then pick one, for example an English variant:

```bash
espeak-ng -v english "Hello in a different voice."
```

### Change the speaking speed

Speed is controlled with `-s`, measured in words per minute. The default is around 175:

```bash
espeak-ng -s 120 "This is spoken slowly."
espeak-ng -s 250 "This is spoken quickly."
```

### Change the pitch

Pitch is controlled with `-p`, from 0 to 99:

```bash
espeak-ng -p 20 "This is a low voice."
espeak-ng -p 70 "This is a high voice."
```

Combine options however you like:

```bash
espeak-ng -v english -s 150 -p 40 -w custom.wav "Custom voice settings saved to a file."
```

## Convert WAV to MP3

eSpeak NG produces WAV files, which are large. If you need a smaller MP3 file, open the WAV in [Audacity](04-audio-cleanup.md) and export it as MP3.

## Troubleshooting

- **"command not found"**: eSpeak NG may not be installed, or its folder may not be in your command path. Re-run the install step for your operating system.
- **No sound**: Check your volume and make sure speakers or headphones are plugged in and selected as the output device.
- **File not created**: Make sure you have write permission in the folder where you are running the command.

## Where to go next

When your WAV files are ready, use [Audacity](04-audio-cleanup.md) to remove background noise, even out the volume, and export clean MP3 files you can play on any device.