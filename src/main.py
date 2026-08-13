"""Aeris - Main entry point for the JARVIS-like AI assistant."""

import sys
import os
import platform

from nlp import NLPProcessor
from voice import VoiceInterface
from personality import Personality
from skills import pc_control, file_generation, research, suggestions


class Aeris:
    """Main Aeris assistant class."""
    
    def __init__(self):
        self.nlp = NLPProcessor()
        self.voice = VoiceInterface()
        self.pc = pc_control.PCControl()
        self.files = file_generation.FileGenerator()
        self.research = research.Research()
        self.suggestions = suggestions.Suggestions()
        self.running = False
    
    def handle_command(self, command: str):
        """Handle a user command."""
        if not command:
            return
        
        # Remove wake word if present
        if command.lower().startswith("hey aeris"):
            remainder = command[len("hey aeris"):].strip()
            if remainder:
                command = remainder
            else:
                command = ""
        
        if not command:
            return
        
        intent = self.nlp.process(command)
        response = self.nlp.generate_response(intent)
        
        # Add personality touches
        response = Personality.get_personality_response(response, {"task_count": 0})
        
        # Execute based on intent type
        cmd_type = intent.get("type", "conversation")
        
        if cmd_type == "open":
            app = intent["params"].get("app", "")
            if app:
                response = self.pc.open_app(app)
            else:
                response = "What app would you like me to open?"
        
        elif cmd_type == "close":
            app = intent["params"].get("app", "")
            if app:
                response = self.pc.close_app(app)
            else:
                response = "What would you like me to close?"
        
        elif cmd_type == "search":
            query = intent["params"].get("query", "")
            if query:
                response = self.research.search_web(query)
            else:
                response = "What would you like me to search for?"
        
        elif cmd_type in ("create", "file"):
            # Parse create command for file generation
            parts = command.split()
            filename = parts[-1] if parts else ""
            if filename:
                response = self.files.create_file(filename)
            else:
                response = "What would you like me to create?"
        
        elif cmd_type == "help":
            response = self._get_help_text()
        
        elif cmd_type == "conversation":
            # Check for suggestions
            response = self.suggestions.get_suggestions(command)
            if not response.startswith("Good") and not response.startswith("I'm"):
                # Keep the conversation response as fallback
                response = self.nlp.generate_response(intent)
        
        else:
            response = self.nlp.generate_response(intent)
        
        print(f"Aeris: {response}")
        self._speak_response(response)
    
    def _speak_response(self, response: str):
        """Simulate speaking the response."""
        print(f"[Speaking]: {response}")
    
    def _get_help_text(self) -> str:
        """Get help text for available commands."""
        return """Aeris can help you with:
- Open applications: "Hey Aeris open [app name]"
- Close applications: "Hey Aeris close [app name]"
- Create files: "Hey Aeris create [filename] [extension]"
- Search the web: "Hey Aeris search for [query]"
- Get suggestions: "Hey Aeris good morning/evening"
- System information and more!

Say 'Hey Aeris' followed by a command to get started."""
    
    def start(self):
        """Start the assistant."""
        self.running = True
        print("=" * 50)
        print("Aeris v1.0.0 - Initializing...")
        print("Say 'Hey Aeris' to wake up.")
        print("=" * 50)
        
        self.voice.listen(self.handle_command)


def main():
    aeris = Aeris()
    aeris.start()


if __name__ == "__main__":
    main()