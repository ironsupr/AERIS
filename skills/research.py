"""Research skills for Aeris."""


class Research:
    """Handles research and information gathering."""
    
    def search_web(self, query: str) -> str:
        """Search the web for a query."""
        try:
            import webbrowser
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Searching web for: {query}"
        except Exception as e:
            return f"Error searching web: {str(e)}"
    
    def get_definition(self, word: str) -> str:
        """Get definition of a word."""
        return f"Definition for '{word}': (feature coming - would use dictionary API)"
    
    def calculate(self, expression: str) -> str:
        """Calculate a mathematical expression."""
        try:
            result = eval(expression)
            return f"{expression} = {result}"
        except Exception:
            return "Sorry, I couldn't calculate that."