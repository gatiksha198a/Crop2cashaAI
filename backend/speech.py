import json
import tempfile
import uuid
import wave
from pathlib import Path
from typing import Literal

from fastapi import HTTPException, UploadFile


Language = Literal["en", "hi", "pa"]

LANGUAGE_NAMES: dict[str, str] = {
    "en": "English",
    "hi": "Hindi",
    "pa": "Punjabi",
}

VOSK_MODEL_DIRS: dict[str, str] = {
    "en": "vosk-model-small-en-us-0.15",
    "hi": "vosk-model-small-hi-0.22",
    "pa": "vosk-model-pa",
}


def detect_voice_intent(text: str) -> dict[str, str]:
    normalized = text.lower()
    if any(word in normalized for word in ["scan", "detect", "photo", "image", "crop waste"]):
        return {"intent": "scan_waste", "route": "/scan"}
    if any(word in normalized for word in ["profit", "income", "earning", "कमाई", "ਲਾਭ"]):
        return {"intent": "calculate_profit", "route": "/profit"}
    if any(word in normalized for word in ["buyer", "market", "sell", "खरीदार", "ਖਰੀਦਦਾਰ"]):
        return {"intent": "find_buyers", "route": "/market"}
    if any(word in normalized for word in ["scheme", "subsidy", "योजना", "ਸਕੀਮ"]):
        return {"intent": "find_schemes", "route": "/schemes"}
    return {"intent": "chat", "route": "/"}


async def transcribe_upload(file: UploadFile, language: Language) -> dict[str, object]:
    try:
        from vosk import KaldiRecognizer, Model
    except ImportError as exc:
        raise HTTPException(
            status_code=503,
            detail="Speech-to-text needs the optional Vosk package. Install backend requirements and add a local Vosk model.",
        ) from exc

    model_path = Path(__file__).parent / "models" / VOSK_MODEL_DIRS[language]
    if not model_path.exists():
        raise HTTPException(
            status_code=503,
            detail=f"Missing {LANGUAGE_NAMES[language]} speech model at {model_path}. Add a Vosk model folder there.",
        )

    suffix = Path(file.filename or "voice.wav").suffix or ".wav"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_audio:
        temp_path = Path(temp_audio.name)
        temp_audio.write(await file.read())

    try:
        with wave.open(str(temp_path), "rb") as audio:
            if audio.getnchannels() != 1 or audio.getsampwidth() != 2:
                raise HTTPException(
                    status_code=415,
                    detail="Upload mono 16-bit PCM WAV audio. Convert browser WebM audio before sending it to this endpoint.",
                )

            recognizer = KaldiRecognizer(Model(str(model_path)), audio.getframerate())
            while True:
                data = audio.readframes(4000)
                if not data:
                    break
                recognizer.AcceptWaveform(data)

            result = json.loads(recognizer.FinalResult())
            transcript = (result.get("text") or "").strip()
            return {
                "text": transcript,
                "language": language,
                "confidence": "local-vosk",
                **detect_voice_intent(transcript),
            }
    finally:
        temp_path.unlink(missing_ok=True)


def synthesize_speech(text: str, language: Language) -> Path:
    try:
        import pyttsx3
    except ImportError as exc:
        raise HTTPException(
            status_code=503,
            detail="Text-to-speech needs the optional pyttsx3 package. Install backend requirements first.",
        ) from exc

    output_dir = Path(tempfile.gettempdir()) / "crop2cashai-speech"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{uuid.uuid4()}.wav"

    engine = pyttsx3.init()
    _select_voice(engine, language)
    engine.setProperty("rate", 155 if language == "en" else 135)
    engine.save_to_file(text, str(output_path))
    engine.runAndWait()

    if not output_path.exists() or output_path.stat().st_size == 0:
        raise HTTPException(status_code=500, detail="Speech synthesis did not produce audio.")
    return output_path


def _select_voice(engine: object, language: Language) -> None:
    hints = {
        "en": ["english", "en_"],
        "hi": ["hindi", "hi_"],
        "pa": ["punjabi", "pa_"],
    }[language]
    for voice in engine.getProperty("voices"):
        voice_text = " ".join(
            str(value).lower()
            for value in [getattr(voice, "id", ""), getattr(voice, "name", ""), getattr(voice, "languages", "")]
        )
        if any(hint in voice_text for hint in hints):
            engine.setProperty("voice", voice.id)
            return
