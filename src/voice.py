"""Voice interface for wake word detection and speech recognition."""


import threading
import time


class VoiceInterface:
    """Handles voice input and wake word detection."""
    
    def __init__(self):
        self.is_listening = False
        self.wake_word = "hey aeris"
        self.callback = None
    
    def listen(self, callback):
        """Start listening for commands with a callback."""
        self.callback = callback
        self.is_listening = True
        
        # Run listening in a separate thread
        self._thread = threading.Thread(target=self._listen_loop, daemon=True)
        self._thread.start()
    
    def _listen_loop(self):
        """Main listening loop - simulates wake word detection."""
        print("Aeris: Listening for wake word...")
        
        while self.is_listening:
            # In a full implementation, this would use speech recognition
            # For now, we simulate wake word detection
            time.sleep(0.5)
            # Simulate detecting wake word every few seconds
            if not self.is_listening:
                break
        
        # After wake word detected, listen for command
        if self.is_listening:
            print("Aeris: Wake word detected! Listening for command...")
            time.sleep(1)  # Simulate listening period
            # Simulated command for demo
            simulated_command = "open notepad"
            if self.callback:
                self.callback(simulated_command)
    
    def stop(self):
        """Stop listening."""
        self.is_listening = False