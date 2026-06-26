import os
from dotenv import load_dotenv

try:
    from elevenlabs import play
    from elevenlabs.client import ElevenLabs
    ELEVENLABS_AVAILABLE = True
except ImportError:
    ELEVENLABS_AVAILABLE = False

class ElevenLabsService:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("ELEVENLABS_API_KEY")
        
        self.client = None
        if not self.api_key:
            print("WARNING: ELEVENLABS_API_KEY is not set. Text-to-Speech will be skipped.")
        elif not ELEVENLABS_AVAILABLE:
            print("WARNING: elevenlabs package is not installed. Text-to-Speech will be skipped.")
        else:
            try:
                self.client = ElevenLabs(api_key=self.api_key)
            except Exception as e:
                print(f"WARNING: Failed to initialize ElevenLabs client: {e}")

    def speak(self, text: str):
        """
        Takes text from the interview workflow and generates natural speech using ElevenLabs.
        """
        if not self.client:
            return # Silent fallback if not configured/available
            
        try:
            # Using turbo model for fast latency, perfect for conversational AI
            audio = self.client.generate(
                text=text,
                voice="Adam", # Pre-made, clear, professional voice
                model="eleven_turbo_v2_5"
            )
            play(audio)
        except Exception as e:
            # Graceful error handling (e.g. if credits run out)
            print(f"\n[Voice Warning] ElevenLabs TTS skipped: {e}")
