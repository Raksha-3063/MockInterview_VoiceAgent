import sys
from services.speech_to_text_service import SpeechToTextService

def main():
    print("=" * 50)
    print("Speech-to-Text Test Script (Faster-Whisper)")
    print("=" * 50)
    
    try:
        stt_service = SpeechToTextService(model_size="base.en")
    except Exception as e:
        print(f"Failed to initialize STT Service: {e}")
        print("Please ensure your microphone is connected and working.")
        sys.exit(1)

    print("\nSetup complete. You can speak into your microphone.")
    print("Press Ctrl+C to exit at any time.")
    print("-" * 50)
    
    try:
        while True:
            text = stt_service.record_and_transcribe()
            if text:
                print(f"\n✅ [You said]: {text}\n")
            else:
                print("\n⚠️ [No audio detected or empty transcription]\n")
    except KeyboardInterrupt:
        print("\n\nExiting test script. Goodbye!")

if __name__ == "__main__":
    main()
