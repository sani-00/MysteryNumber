"""Core classes and rules for THE MYSTERY NUMBER."""

from dataclasses import dataclass
import random


@dataclass
class Player:
    """Store a player's name and score."""

    name: str
    score: int = 0

    def __post_init__(self) -> None:
        self.name = self.name.strip() or "Unknown Player"
        if self.score < 0:
            raise ValueError("A score cannot be negative.")

    def __str__(self) -> str:
        return f"{self.name}: {self.score} points"


@dataclass(frozen=True)
class Difficulty:
    """Store the number range, attempts, and base score for a level."""

    name: str
    minimum: int
    maximum: int
    attempts: int
    base_score: int

    def __post_init__(self) -> None:
        if self.minimum > self.maximum:
            raise ValueError("Minimum must not be greater than maximum.")
        if self.attempts < 1 or self.base_score < 0:
            raise ValueError("Attempts must be positive and score cannot be negative.")


class NumberGame:
    """Choose a secret number and check the player's guesses."""

    def __init__(self, difficulty: Difficulty, secret_number: int | None = None):
        self.difficulty = difficulty
        if secret_number is None:
            secret_number = random.randint(difficulty.minimum, difficulty.maximum)
        if not difficulty.minimum <= secret_number <= difficulty.maximum:
            raise ValueError("Secret number is outside the difficulty range.")
        self.secret_number = secret_number

    def check_guess(self, guess: int) -> str:
        """Return CORRECT, TOO LOW, or TOO HIGH for a valid integer guess."""
        if isinstance(guess, bool) or not isinstance(guess, int):
            raise TypeError("Guess must be an integer.")
        if not self.difficulty.minimum <= guess <= self.difficulty.maximum:
            raise ValueError("Guess is outside the difficulty range.")
        if guess == self.secret_number:
            return "CORRECT"
        if guess < self.secret_number:
            return "TOO LOW"
        return "TOO HIGH"


def attempt_countdown(total_attempts: int):
    """Yield the number of attempts available, counting down to one."""
    if isinstance(total_attempts, bool) or not isinstance(total_attempts, int):
        raise TypeError("Total attempts must be an integer.")
    if total_attempts < 0:
        raise ValueError("Total attempts cannot be negative.")
    for remaining in range(total_attempts, 0, -1):
        yield remaining
