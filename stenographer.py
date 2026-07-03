import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import queue
import time

# ----------------------------
# MODEL
# ----------------------------
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

# ----------------------------
# AUDIO SETTINGS
# ----------------------------
SAMPLE_RATE = 16000
BLOCK_SIZE = 1024  # small chunks (~60ms)

audio_queue = queue.Queue()

# ----------------------------
# SIMPLE VAD (energy-based)
# ----------------------------
SILENCE_THRESHOLD = 0.01
SILENCE_LIMIT_SEC = 1.0


def is_speech(audio_chunk: np.ndarray) -> bool:
    energy = np.sqrt(np.mean(audio_chunk ** 2))
    return energy > SILENCE_THRESHOLD


# ----------------------------
# AUDIO CALLBACK
# ----------------------------
def callback(indata, frames, time_info, status):
    audio_queue.put(indata.copy())


# ----------------------------
# TRANSCRIBE BUFFER
# ----------------------------
def transcribe_audio(audio_buffer):
    if len(audio_buffer) == 0:
        return

    audio = np.concatenate(audio_buffer).astype(np.float32).flatten()

    segments, _ = model.transcribe(audio)

    for segment in segments:
        print(segment.text.strip())


# ----------------------------
# MAIN LOOP
# ----------------------------
def live_transcribe():
    print("🎤 Listening... (Ctrl+C to stop)\n")

    buffer = []
    silence_start = None
    in_speech = False

    with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            callback=callback,
            blocksize=BLOCK_SIZE,
    ):

        while True:
            chunk = audio_queue.get()
            chunk = chunk.flatten()

            if is_speech(chunk):
                buffer.append(chunk)
                in_speech = True
                silence_start = None

            else:
                if in_speech:
                    if silence_start is None:
                        silence_start = time.time()

                    elif time.time() - silence_start > SILENCE_LIMIT_SEC:
                        # End of phrase → transcribe
                        transcribe_audio(buffer)

                        buffer = []
                        in_speech = False
                        silence_start = None