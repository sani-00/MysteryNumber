"""Load and save player scores as JSON."""

import json
from pathlib import Path

from mystery_number.game import Player


class ScoreBoard:
    """Manage saved player scores."""

    def __init__(self, file_path: Path | str | None = None):
        self.file_path = Path(file_path) if file_path else (
            Path(__file__).resolve().parent.parent / "data" / "scores.json"
        )

    def load_scores(self) -> list[Player]:
        """Load scores; return an empty list if the file is missing or invalid."""
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, json.JSONDecodeError):
            return []

        if not isinstance(data, list):
            return []

        players = []
        for item in data:
            if not isinstance(item, dict):
                continue
            name = item.get("name")
            score = item.get("score")
            if isinstance(name, str) and isinstance(score, int) and not isinstance(score, bool):
                if score >= 0:
                    players.append(Player(name, score))
        return players

    def save_scores(self, players: list[Player]) -> bool:
        """Write scores to JSON and report whether saving succeeded."""
        data = [{"name": player.name, "score": player.score} for player in players]
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
        except OSError:
            return False
        return True

    def add_score(self, player: Player) -> bool:
        """Add a score and save the updated list."""
        players = self.load_scores()
        players.append(player)
        return self.save_scores(players)

    def top_scores(self, limit: int = 5) -> list[Player]:
        """Return the highest scores first."""
        if limit < 0:
            raise ValueError("Limit cannot be negative.")
        players = self.load_scores()
        return sorted(players, key=lambda player: player.score, reverse=True)[:limit]
