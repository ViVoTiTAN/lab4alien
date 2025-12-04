# repository.py
from typing import List, Dict, Any
from models import Alien


class AlienRepository:
    """
    Manages the list of Alien objects.
    """

    def __init__(self):
        self.aliens: List[Alien] = []

    def populate(self, raw_data: List[Dict[str, Any]]):
        """Maps raw data to Alien objects."""
        for entry in raw_data:
            new_alien = Alien(
                alien_id=entry.get("id"),
                species_type=entry.get("type"),
                traits=entry.get("traits", {})
            )
            self.aliens.append(new_alien)

    def get_all(self) -> List[Alien]:
        return self.aliens