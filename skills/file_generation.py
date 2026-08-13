"""File generation skills for Aeris."""

import os


class FileGenerator:
    """Handles file creation and generation."""
    
    def create_file(self, filename: str, content: str = "", file_type: str = "txt") -> str:
        """Create a new file with content."""
        try:
            if not filename.endswith(f".{file_type}"):
                filename = f"{filename}.{file_type}"
            
            with open(filename, "w") as f:
                f.write(content)
            
            return f"Created file: {filename}"
        except Exception as e:
            return f"Error creating file: {str(e)}"
    
    def create_folder(self, folder_name: str) -> str:
        """Create a new folder."""
        try:
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)
            return f"Created folder: {folder_name}"
        except Exception as e:
            return f"Error creating folder: {str(e)}"
    
    def write_to_file(self, filename: str, content: str) -> str:
        """Append content to an existing file."""
        try:
            with open(filename, "a") as f:
                f.write(content)
            return f"Added content to {filename}"
        except Exception as e:
            return f"Error writing to file: {str(e)}"