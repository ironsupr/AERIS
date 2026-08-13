"""Personality module for Aeris - makes her more like JARVIS."""


class Personality:
    """Aeris's personality and response style."""
    
    @staticmethod
    def get_personality_response(base_response: str, context: dict = None) -> str:
        """Add personality flavor to a base response."""
        if not context:
            context = {}
        
        # Add subtle personality touches
        personality_additions = []
        
        # Time-based greetings
        import datetime
        hour = datetime.datetime.now().hour
        if 5 <= hour < 12:
            personality_additions.append("Good morning, ")
        elif 12 <= hour < 18:
            personality_additions.append("Good afternoon, ")
        elif 18 <= hour or hour < 5:
            personality_additions.append("Good evening, ")
        
        # Add the base response
        result = "".join(personality_additions) + base_response
        
        # Add occasional JARVIS-style comments
        if context and context.get("task_count", 0) > 3:
            result += " \n*I notice you've been quite busy. Would you like me to help optimize anything?*"
        
        return result