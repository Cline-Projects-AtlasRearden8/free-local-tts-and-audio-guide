# Piper TTS: Natural-Sounding Offline Speech

## What Piper does

Piper is a free, open-source text-to-speech system that runs entirely on your computer. It reads a text file and produces an audio file, usually in WAV format, using a voice model you download once. Because the voice model lives on your machine, Piper works without an internet connection after setup, and your text is never sent to a remote server.

Piper's voices sound much more natural than older computerized speech. It is a good choice if you are creating narration for an article, a book chapter, or any document you want to listen to.

## What you need

- A computer running Linux or Windows.
- About 100 to 500 megabytes of free space per voice model.
- The Piper executable and at least one voice model file.

## Install Piper on Linux

The fastest way to get Piper on Linux is to download a prebuilt binary from the official Piper releases.

Open a terminal and run these commands one at a time:

```bash
# Create a folder for your audio tools
mkdir -p ~/tts-tools/piper
cd ~/tts-tools/piper

# Download the Piper binary for Linux
curl -LO https://github.com/rhasspy/piper/releases/latest/download/piper-linux-x86_64

# Make it executable
chmod +x piper-linux-x86_64

# Check that it runs
./piper-linux-x86_64 --help
```

If the last command prints usage information instead of an error, Piper is installed correctly.

### Download a voice model

Piper needs a voice model to speak. Models come as an `.onnx` file (the voice) and a `.onnx.json` file (the model description). Download both for the same voice.

For example, to download an American English voice:

```bash
cd ~/tts-tools/piper
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx.json
```

You can find the full list of available voices on the Piper GitHub releases page. Pick one voice to start with; you can add more later.

### Test Piper with a sentence

Create a short text file:

```bash
echo "Hello, this is Piper running offline on my computer." > test.txt
```

Run Piper to generate speech:

```bash
./piper-linux-x86_64 -m en_US-lessac-medium.onnx -f test.txt -w test.wav
```

What the flags mean:

- `-m` points to the voice model file.
- `-f` is the input text file.
- `-w` names the output WAV audio file.

You should now have a file called `test.wav`. Play it with your computer's media player to hear Piper's voice.

## Install Piper on Windows

### Download Piper

1. Open your web browser and go to the Piper GitHub releases page.
2. Download `piper-windows-x86_64.zip`.
3. Extract the zip to a folder such as `C:\tts-tools\piper`.
4. Inside that folder you will see `piper.exe`.

### Download a voice model

In the same folder, download the voice model files. For example, open PowerShell in the Piper folder and run:

```powershell
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx
curl -LO https://github.com/rhasspy/piper/releases/latest/download/en_US-lessac-medium.onnx.json
```

### Test Piper with a sentence

Open PowerShell in the Piper folder and create a text file:

```powershell
"Hello, this is Piper running offline on my computer." | Out-File -FilePath test.txt -Encoding utf8
```

Run Piper:

```powershell
.\piper.exe -m en_US-lessac-medium.onnx -f test.txt -w test.wav
```

You should now have `test.wav` in the same folder. Double-click it to play.

## Generate speech from a longer file

To convert an entire document, point Piper at the file:

```bash
./piper-linux-x86_64 -m en_US-lessac-medium.onnx -f my-chapter.txt -w my-chapter.wav
```

On Windows:

```powershell
.\piper.exe -m en_US-lessac-medium.onnx -f my-chapter.txt -w my-chapter.wav
```

The output is a WAV file. WAV files are large but high quality. If you need a smaller MP3 file, convert it in Audacity as described in [Audio Cleanup with Audacity](04-audio-cleanup.md).

## Choose a different voice

Piper offers many voices for different languages and accents. To switch voices:

1. Download the new `.onnx` and `.onnx.json` files into your Piper folder.
2. Run Piper again with `-m` pointing to the new model file.

You do not need to reinstall Piper to change voices.

## Troubleshooting

- **"command not found" or "'piper' is not recognized"**: Make sure you are in the Piper folder, or provide the full path to the `piper` or `piper.exe` file.
- **No sound output**: Check your computer's volume and make sure the WAV file was created. Play it in a media player to confirm the file itself works.
- **Voice sounds strange**: Confirm you downloaded both the `.onnx` and `.onnx.json` files for the same voice, and that the filenames match exactly in the `-m` flag.

## Where to go next

Once you have generated WAV files with Piper, you can clean them up or convert them to MP3 using [Audacity](04-audio-cleanup.md). If Piper feels like overkill for a quick preview, try [eSpeak NG](03-espeak-ng.md), which starts faster and uses a smaller voice.