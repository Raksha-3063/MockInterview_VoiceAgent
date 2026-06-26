import os
import tempfile
import speech_recognition as sr
from faster_whisper import WhisperModel

class SpeechToTextService:
    def __init__(self, model_size="base.en"):
        print(f"Initializing Speech-to-Text with faster-whisper model: {model_size}...")
        # Using CPU and int8 compute type for maximum compatibility on student hardware
        self.model = WhisperModel(model_size, device="cpu", compute_type="int8")
        self.recognizer = sr.Recognizer()
        
        # Adjust thresholds for more natural conversational pauses
        self.recognizer.pause_threshold = 1.2
        self.recognizer.non_speaking_duration = 0.5

    def record_and_transcribe(self) -> str:
        """
        Records audio from the default microphone using Voice Activity Detection (silence detection).
        Transcribes the recorded audio using local faster-whisper and returns the text.
        """
        with sr.Microphone() as source:
            print("\n🎤 Listening... (Start speaking. I will process when you stop.)")
            # Calibrate for ambient noise to improve silence detection
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                # Capture the audio. Timeout if no speech is detected after 15 seconds.
                audio_data = self.recognizer.listen(source, timeout=15)
            except sr.WaitTimeoutError:
                print("Listening timed out. No speech detected.")
                return ""
            except Exception as e:
                print(f"Microphone error: {e}")
                return ""

        print("⚙️ Processing audio...")
        
        # Save the audio data to a temporary WAV file for faster-whisper to read
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_wav:
            temp_wav.write(audio_data.get_wav_data())
            temp_wav_path = temp_wav.name

        try:
            # Transcribe the audio file
            segments, info = self.model.transcribe(temp_wav_path, beam_size=5)
            
            # Combine all transcribed segments into a single string
            transcription = "".join([segment.text for segment in segments])
            return transcription.strip()
        except Exception as e:
            print(f"Transcription error: {e}")
            return ""
        finally:
            # Always clean up the temporary file
            if os.path.exists(temp_wav_path):
                os.remove(temp_wav_path)
