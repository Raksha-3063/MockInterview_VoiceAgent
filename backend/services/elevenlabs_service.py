import os
from elevenlabs.client import ElevenLabs

class ElevenLabsService:
    def __init__(self):
        api_key = os.getenv("ELEVENLABS_API_KEY")
        if not api_key:
            print("WARNING: ELEVENLABS_API_KEY is not set.")
        self.client = ElevenLabs(api_key=api_key)
        # Using a professional default voice (Rachel)
        self.voice_id = "21m00Tcm4TlvDq8ikWAM" 

    def generate_audio(self, text: str) -> bytes:
        """
        Generates TTS audio and returns the MP3 bytes.
        Does NOT play the audio on the server.
        """
        print(f"[ElevenLabs] Generating AI voice for text (length: {len(text)})...")
        try:
            audio_stream = self.client.generate(
                text=text,
                voice=self.voice_id,
                model="eleven_monolingual_v1"
            )
            
            # Combine the generator chunks into a single byte string
            audio_bytes = b"".join(list(audio_stream))
            return audio_bytes
            
        except Exception as e:
            print(f"[ElevenLabs Error] Failed to generate speech: {e}")
            return b""
