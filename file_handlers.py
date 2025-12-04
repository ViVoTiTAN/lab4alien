# file_handlers.py
import json
from typing import List, Dict, Any
from models import Alien

class AlienLoader:
    """Reads raw JSON data."""
    def __init__(self, filepath: str):
        self.filepath = filepath

    def load_data(self) -> List[Dict[str, Any]]:
        try:
            with open(self.filepath, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"[ERROR] File {self.filepath} not found.")
            return []
        except json.JSONDecodeError:
            print(f"[ERROR] Failed to decode JSON.")
            return []

class ReportGenerator:
    """Writes the results to a file."""
    def __init__(self, filename: str):
        self.filename = filename

    def save_report(self, aliens: List[Alien]):
        output_data = [alien.to_dict() for alien in aliens]
        with open(self.filename, 'w') as file:
            json.dump(output_data, file, indent=4)
        print(f"[INFO] Saved report to {self.filename}")