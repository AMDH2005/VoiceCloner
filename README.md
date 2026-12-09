# Voice Cloner

A small Python script made for Ohio University's AI3100 course that clones a voice from a short audio sample and uses it to read a poem (or any text) aloud. It uses [F5-TTS](https://github.com/SWivid/F5-TTS), a zero-shot text-to-speech model.

## What it uses

- **Python 3.10+**
- **[f5-tts](https://pypi.org/project/f5-tts/)**, which pulls in PyTorch, torchaudio, and the Hugging Face tools
- **ffmpeg**, for audio handling
- **An NVIDIA GPU (recommended).** It runs on CPU, but it is much slower.

On the first run, F5-TTS downloads its model weights from Hugging Face. Because `ref_text` is left empty, it also downloads a Whisper model to transcribe your reference audio automatically. Expect a one-time wait and an internet connection requirement.

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install PyTorch for your hardware first (see https://pytorch.org/get-started/locally/)
pip install f5-tts
```

Install ffmpeg if you don't have it:

- macOS: `brew install ffmpeg`
- Ubuntu/Debian: `sudo apt install ffmpeg`
- Windows: `winget install ffmpeg`

## Choosing your files

The script reads its files from three variables at the top of `voiceCloner.py`. Edit them to point at your own files:

```python
REF_AUDIO = "me.wav"      # recording of the voice to clone
POEM_FILE = "poem.txt"    # text file with the words to speak
OUTPUT = "cloned_poem.wav"  # where the generated audio is saved
```

| Variable    | What it is                                  | Notes                                                        |
|-------------|---------------------------------------------|--------------------------------------------------------------|
| `REF_AUDIO` | A recording of the voice you want to clone  | Clean speech, no music or background noise. About 5 to 12 seconds works best. |
| `POEM_FILE` | A UTF-8 text file with the text to be read  | Plain text. Line breaks and punctuation affect pacing.       |
| `OUTPUT`    | Path for the generated `.wav` file          | Overwritten each run.                                        |

## Usage

1. Put your reference recording and text file in the project folder (or set the paths as above).
2. Run:

```bash
python voiceCloner.py
```

3. The cloned audio is saved to the `OUTPUT` path, and the script prints `Saved cloned_poem.wav`.

## Tips

- **Better results:** use a clear, single-speaker recording with a natural speaking tone.
- **Accuracy:** you can pass the exact transcript of your reference audio by setting `ref_text="..."` in the `infer()` call instead of `""`. This skips auto-transcription and often improves quality.
- **Long poems:** very long text may sound better if split into smaller chunks.

## Privacy and ethics

Only clone voices you have permission to use, and don't use generated audio to impersonate someone. The `.gitignore` excludes `.wav` files so voice recordings aren't committed by accident.
