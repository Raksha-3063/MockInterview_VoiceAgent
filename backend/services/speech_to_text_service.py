import os
from faster_whisper import WhisperModel

class SpeechToTextService:
    def __init__(self, model_size="base.en"):
        print(f"Initializing Speech-to-Text with faster-whisper model: {model_size}...")
        self.model = WhisperModel(model_size, device="cpu", compute_type="int8")

    def transcribe_file(self, audio_path: str) -> str:
        """
        Transcribes an uploaded audio file using local faster-whisper and returns the text.
        """
        print(f"[STT] Processing audio from {audio_path}...")
        try:
            segments, info = self.model.transcribe(audio_path, beam_size=5)
            transcription = "".join([segment.text for segment in segments])
            return transcription.strip()
        except Exception as e:
            print(f"Transcription error: {e}")
            return ""
