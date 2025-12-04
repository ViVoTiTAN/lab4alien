# models.py
from typing import Dict, Any, Optional

class Alien:
    """
    Represents a single alien entity.
    """
    def __init__(self, alien_id: int, species_type: str, traits: Dict[str, Any]):
        self.id = alien_id
        self.species_type = species_type
        self.traits = traits
        self.assigned_universe: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Helper to convert object back to dictionary for JSON writing."""
        return {
            "id": self.id,
            "type": self.species_type,
            "traits": self.traits,
            "universe": self.assigned_universe
        }

    def __str__(self):
        return f"ID: {self.id} | Type: {self.species_type} | Universe: {self.assigned_universe}"