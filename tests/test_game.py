"""Tests for game rules and score storage."""

import json

import pytest

from mystery_number.game import (
    Difficulty,
    NumberGame,
    Player,
    attempt_countdown,
)
from mystery_number.scoreboard import ScoreBoard


@pytest.fixture
def easy_level():
    return Difficulty("Easy", 1, 20, 7, 10)


def test_player_str():
    assert str(Player("Mia", 15)) == "Mia: 15 points"


def test_player_empty_name_uses_fallback():
    assert Player("   ").name == "Unknown Player"


def test_player_rejects_negative_score():
    with pytest.raises(ValueError):
        Player("Mia", -1)


def test_correct_guess(easy_level):
    assert NumberGame(easy_level, 12).check_guess(12) == "CORRECT"


def test_low_and_high_guesses(easy_level):
    game = NumberGame(easy_level, 12)
    assert game.check_guess(5) == "TOO LOW"
    assert game.check_guess(18) == "TOO HIGH"


def test_guess_outside_range_is_rejected(easy_level):
    with pytest.raises(ValueError):
        NumberGame(easy_level, 12).check_guess(21)


def test_guess_must_be_integer(easy_level):
    with pytest.raises(TypeError):
        NumberGame(easy_level, 12).check_guess(True)


def test_secret_number_must_be_in_range(easy_level):
    with pytest.raises(ValueError):
        NumberGame(easy_level, 21)


def test_countdown_generator():
    assert list(attempt_countdown(4)) == [4, 3, 2, 1]
    assert list(attempt_countdown(0)) == []


def test_countdown_rejects_negative_value():
    with pytest.raises(ValueError):
        list(attempt_countdown(-1))


def test_scoreboard_saves_and_loads(tmp_path):
    board = ScoreBoard(tmp_path / "nested" / "scores.json")
    assert board.add_score(Player("Mia", 25)) is True
    assert board.load_scores() == [Player("Mia", 25)]


def test_scoreboard_handles_missing_file(tmp_path):
    board = ScoreBoard(tmp_path / "missing.json")
    assert board.load_scores() == []


def test_scoreboard_handles_broken_json(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("not json", encoding="utf-8")
    assert ScoreBoard(path).load_scores() == []


def test_top_scores_are_sorted_and_limited(tmp_path):
    board = ScoreBoard(tmp_path / "scores.json")
    board.save_scores([Player("A", 10), Player("B", 30), Player("C", 20)])
    assert board.top_scores(2) == [Player("B", 30), Player("C", 20)]


def test_scoreboard_ignores_invalid_rows(tmp_path):
    path = tmp_path / "scores.json"
    path.write_text(json.dumps([{"name": "A", "score": 5}, {"name": 3, "score": 9}]))
    assert ScoreBoard(path).load_scores() == [Player("A", 5)]
