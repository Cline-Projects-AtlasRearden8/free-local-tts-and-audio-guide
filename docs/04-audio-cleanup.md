# Audio Cleanup with Audacity

## What Audacity does

Audacity is a free, open-source audio editor. You can use it to clean up recordings made with your phone or computer, remove background hum and hiss, even out the volume, and export clean MP3 files. It runs entirely on your computer, so your recordings stay private.

This section walks through a beginner cleanup workflow:

1. Import an audio file.
2. Remove background noise.
3. Normalize the volume.
4. Export an MP3.

No audio-engineering experience is required.

## Install Audacity on Linux

On Debian or Ubuntu:

```bash
sudo apt update
sudo apt install audacity
```

On Fedora:

```bash
sudo dnf install audacity
```

Launch Audacity from your applications menu or by running `audacity` in a terminal.

## Install Audacity on Windows

1. Go to the official Audacity website at audacityteam.org.
2. Download the Windows installer.
3. Run the installer and follow the prompts.
4. Launch Audacity from your Start menu.

## Step 1: Import your audio file

1. Open Audacity.
2. Choose **File > Open** and select your WAV or other audio file.
3. The file appears as a waveform (a visual picture of the sound) in the main window.

If you generated a WAV file with [Piper TTS](02-piper-tts.md) or [eSpeak NG](03-espeak-ng.md), open that file here.

## Step 2: Remove background noise

Background noise is the constant hum, hiss, or fan sound behind a voice recording. Audacity can reduce it in two steps.

### Capture the noise profile

1. Select a portion of the recording that contains only background noise and no voice. Click and drag with your mouse over a few seconds of silence at the beginning or end of the track.
2. Choose **Effect > Noise Removal and Repair > Noise Reduction**.
3. Click **Get Noise Profile**. Audacity now knows what the background noise sounds like.

### Reduce the noise across the whole recording

1. Choose **Select > All** to select the entire track.
2. Choose **Effect > Noise Removal and Repair > Noise Reduction** again.
3. Leave the default settings (Noise reduction 12 dB, Sensitivity 6, Frequency smoothing 3) for a first pass, then click **Apply**.
4. Listen to the result. If voices sound muffled, press **Edit > Undo Noise Reduction** and try a lower noise reduction value, such as 6 or 9 dB.

## Step 3: Normalize the volume

Normalization makes the loudest parts of the recording reach a consistent level without distorting. This helps quiet passages become easier to hear.

1. Choose **Select > All**.
2. Choose **Effect > Volume and Compression > Normalize**.
3. Set **Peak amplitude** to -1.0 dB.
4. Click **Apply**.

The waveform should now fill more of the track evenly, and the volume should be easier to listen to.

## Step 4: Export a clean MP3

1. Choose **File > Export > Export as MP3**.
2. Choose a folder and give the file a name, such as `clean-chapter.mp3`.
3. In the export options, leave the quality at a standard setting such as **128 kbps** or higher. Higher quality makes a larger file.
4. Click **Save**.
5. If Audacity asks for metadata (title, artist), you can fill it in or click **OK** to skip it.

You now have an MP3 file you can play on your phone, computer, or any media player.

## Clean up a phone voice memo

Here is the full workflow for a typical voice memo:

1. Copy the voice memo from your phone to your computer.
2. Open it in Audacity (**File > Open**).
3. Select a few seconds of background-only noise and capture the noise profile (**Effect > Noise Removal and Repair > Noise Reduction > Get Noise Profile**).
4. Select all (**Select > All**) and apply noise reduction.
5. Normalize the volume (**Effect > Volume and Compression > Normalize**, -1.0 dB peak).
6. Export as MP3 (**File > Export > Export as MP3**).

Save the MP3 with a clear name so you can find it later.

## Tips for better recordings

- Record in a quiet room with the windows closed.
- Keep the phone or microphone about six to twelve inches from your mouth.
- Speak at a steady distance; do not move the device while talking.
- A short test recording helps you catch noise problems before recording a long document.

## Troubleshooting

- **I cannot find the MP3 export option**: On some Linux builds, MP3 export requires an additional library. Install `libmp3lame` through your package manager, or export as WAV instead (WAV plays everywhere and is higher quality, though the file is larger).
- **The recording sounds muffled after noise reduction**: Undo the effect and use a lower noise reduction value, or select a smaller noise-only section for the profile.
- **The volume is still uneven**: Try **Effect > Volume and Compression > Compressor** after normalization, with default settings, to bring quiet and loud parts closer together.

## Where to go next

You now have a complete offline workflow: generate speech with [Piper TTS](02-piper-tts.md) or [eSpeak NG](03-espeak-ng.md), then clean it up and export it with Audacity. Everything runs on your computer, with no accounts or fees.