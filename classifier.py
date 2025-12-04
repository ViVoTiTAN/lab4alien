# classifier.py
from typing import List
from models import Alien


class UniverseClassifier:
    """
    Logic to distinguish universes.
    """

    @staticmethod
    def classify_all(aliens: List[Alien]):
        for alien in aliens:
            alien.assigned_universe = UniverseClassifier._determine_universe(alien)

    @staticmethod
    def _determine_universe(alien: Alien) -> str:
        """
        TODO: Update this logic based on the specific rules in the Github repo.
        """
        traits = alien.traits

        # Example Logic based on 'traits'
        if traits.get("skin") == "green":
            return "Marvel Universe"
        elif traits.get("skin") == "red":
            return "DC Universe"
        else:
            return "Star Wars Universe"