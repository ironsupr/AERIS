"""NLP processor for understanding user commands."""


class NLPProcessor:
    """Processes natural language commands and generates responses."""
    
    def __init__(self):
        self.intent_keywords = {
            "open": ["open", "launch", "start", "run"],
            "close": ["close", "exit", "quit", "stop"],
            "search": ["search", "find", "look up", "google"],
            "file": ["create", "make", "new file", "save"],
            "help": ["help", "what can you do", "commands"],
            "time": ["time", "date"],
            "system": ["system", "settings"],
        }
    
    def process(self, command: str) -> dict:
        """Process a command and return intent dict."""
        command_lower = command.lower().strip()
        intent = {"command": command_lower, "params": {}}
        
        for intent_type, keywords in self.intent_keywords.items():
            for keyword in keywords:
                if keyword in command_lower:
                    intent["type"] = intent_type
                    # Extract potential parameters
                    if intent_type == "open":
                        # Extract the app name (last meaningful word)
                        words = [w for w in command_lower.split() if w not in keywords]
                        if words:
                            intent["params"]["app"] = words[-1]
                    if intent_type == "close":
                        # Extract the app name to close
                        words = [w for w in command_lower.split() if w not in keywords]
                        if words:
                            intent["params"]["app"] = words[-1]
                    break
            if "type" in intent:
                break
        
        if "type" not in intent:
            intent["type"] = "conversation"
        
        return intent
    
    def generate_response(self, intent: dict) -> str:
        """Generate a response based on the processed intent."""
        cmd_type = intent.get("type", "conversation")
        
        responses = {
            "open": lambda: f"I can help open {intent['params'].get('app', 'that app')}. What would you like to open?",
            "close": lambda: "I'll close that for you.",
            "search": lambda: f"I'll search for {intent['params'].get('query', 'that information')}.",
            "file": lambda: "I can help create or manage files. What would you like to create?",
            "help": lambda: self._get_help_text(),
            "time": lambda: f"The current time is... (feature coming soon)",
            "system": lambda: "I can help with system controls. What do you need?",
            "conversation": lambda: "Hello! I'm Aeris, your AI assistant. How can I help you today?",
        }
        
        if cmd_type in responses:
            return responses[cmd_type]()
        
        return "I'm not sure how to help with that. Say 'Hey Aeris help' to see what I can do."
    
    def _get_help_text(self) -> str:
        """Get help text for available commands."""
        return """Aeris can help you with:
- Open applications and files
- Search the web and find information
- Create and manage files
- Control your PC
- Answer questions and have conversations
- Give suggestions and recommendations

Say 'Hey Aeris' followed by a command to get started."""