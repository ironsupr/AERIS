"""Suggestions skills for Aeris."""


class Suggestions:
    """Provides proactive suggestions based on context."""
    
    def __init__(self):
        self.suggestion_patterns = {
            "time_of_day": {
                "morning": "Good morning! Would you like me to check your schedule or give you a weather update?",
                "evening": "Good evening! Would you like me to help you wrap up for the day?",
            },
            "common_tasks": {
                "schedule": "I can check your calendar and schedule. Would you like that?",
                "emails": "I can help you draft or organize emails.",
                "documents": "I can help you create or organize documents.",
            }
        }
    
    def get_suggestions(self, context: str = "") -> str:
        """Get suggestions based on context."""
        lower_ctx = context.lower()
        
        # Time-based suggestions
        if any(word in lower_ctx for word in ["morning", "good morning"]):
            return "Good morning! I can help you check your schedule, weather, or get started with your day. What would you like?"
        
        if any(word in lower_ctx for word in ["evening", "good night", "late"]):
            return "Good evening! I can help you organize tomorrow's tasks or wrap up for the day."
        
        # Task-based suggestions
        if "schedule" in lower_ctx or "calendar" in lower_ctx:
            return "I can check your calendar and schedule. Would you like me to do that?"
        
        if "email" in lower_ctx:
            return "I can help you draft or organize emails. What do you need?"
        
        return "I'm here to help! Ask me about opening apps, creating files, searching the web, or just chat."