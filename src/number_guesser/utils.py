import json
import os
from pathlib import Path
from typing import Dict, Any


def save_stats(stats: Dict[str, Any], filename: str = "game_stats.json") -> bool:
    """Save game statistics to a JSON file"""

    try:
        stats_dir = Path.home() / ".number_guesser"
        stats_dir.mkdir(exists_ok=True)


        stats_file = stats_dir / filename
        with open(stats_file, 'w') as f:
            json.dump(stats, f, indent=2)

        return True
    except Exception:
        return False


def load_stats(filename: str= "game_stats.json") -> Dict[str, Any]:
    """Load game statistics from a JSON file"""
    try:
        stats_file = Path.home() / ".number_guesser" / filename
        if stats_file.exists():
            with open(stats_file, 'r') as f:
                return json.load(f)

    except Exception:
        pass

    return {}

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else clear)        