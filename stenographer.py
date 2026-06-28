from faster_whisper import WhisperModel

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)


def speech_to_text(filepath: str, ) -> str:
    segments, info = model.transcribe(filepath)
    text = []
    for _segment in segments:
        print(_segment.text)
        text.append(_segment.text)
    result = "".join(text)

    return result
