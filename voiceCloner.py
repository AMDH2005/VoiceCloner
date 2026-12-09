from f5_tts.api import F5TTS

REF_AUDIO = "me.wav"      # recording of my voice
POEM_FILE = "poem.txt"    # text file with the poem
OUTPUT = "cloned_poem.wav"

poem = open(POEM_FILE, encoding="utf-8").read().strip()

F5TTS().infer(ref_file=REF_AUDIO, ref_text="", gen_text=poem, file_wave=OUTPUT)
print("Saved", OUTPUT)