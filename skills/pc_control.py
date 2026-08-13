"""PC control skills for Aeris."""


import subprocess
import os
import platform


class PCControl:
    """Handles PC control operations."""
    
    def __init__(self):
        self.os = platform.system().lower()
    
    def open_app(self, app_name: str) -> str:
        """Open an application by name."""
        try:
            if self.os == "windows":
                subprocess.Popen([app_name + ".exe"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.os == "darwin":
                subprocess.Popen(["open", "-a", app_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.Popen([app_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Opening {app_name}..."
        except Exception as e:
            return f"Sorry, I couldn't open {app_name}. Error: {str(e)}"
    
    def close_app(self, app_name: str) -> str:
        """Close an application."""
        try:
            if self.os == "windows":
                subprocess.run(["taskkill", "/f", "/im", app_name + ".exe"], 
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.os == "darwin":
                subprocess.run(["pkill", "-f", app_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.run(["pkill", "-f", app_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Closing {app_name}..."
        except Exception as e:
            return f"Sorry, I couldn't close {app_name}."
    
    def get_system_info(self) -> str:
        """Get system information."""
        info = f"OS: {platform.system()} {platform.release()}\n"
        info += f"Processor: {platform.processor()}\n"
        info += f"Python version: {platform.python_version()}"
        return info
    
    def take_screenshot(self, filename: str = "screenshot.png") -> str:
        """Take a screenshot."""
        try:
            import pyautogui
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            return f"Screenshot saved as {filename}"
        except ImportError:
            return "pyautogui not installed. Cannot take screenshot."
        except Exception as e:
            return f"Error taking screenshot: {str(e)}"