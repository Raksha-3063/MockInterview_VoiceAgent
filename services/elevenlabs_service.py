import os
from dotenv import load_dotenv

class ElevenLabsService:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("ELEVENLABS_API_KEY")
        self.agent_id = os.getenv("ELEVENLABS_AGENT_ID")
        
        if not self.api_key:
            print("WARNING: ELEVENLABS_API_KEY is not set.")
            
        if not self.agent_id:
            print("WARNING: ELEVENLABS_AGENT_ID is not set.")

    def test_connection(self):
        """
        Verify that the configuration is present.
        In later phases, this will initiate the actual WebSocket or streaming connection.
        """
        if self.api_key and self.agent_id:
            return True
        return False

    def start_conversation(self):
        """
        To be implemented in Phase 2:
        Connect to the ElevenLabs Conversational AI Agent using websockets/audio streaming.
        """
        pass
