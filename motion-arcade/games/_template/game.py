"""Starter game implementation copied when creating a new MotionArcade game.

Replace `TemplateGame` with your game class, keep all game-local resources in
`games/<game_name>/assets/`, and consume only standardized events from
`core.input_events`.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class TemplateGame(BaseGame):
    """Minimal `BaseGame` template (copy `_template/` to build a new game)."""

    def init(self) -> None:
        """Reset score, entities, and timers before a new round begins."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game gesture/pose instructions shown in `TutorialView`."""
        return {
            "title": "Template Game",
            "required_gestures": ["swipe", "pinch"],
            "instructions": [
                "Raise your hand inside the frame.",
                "Test a quick swipe and pinch before starting.",
            ],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Advance game logic using delta time `dt` and normalized input events."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Render the current game frame onto `surface`."""
        _ = surface

    def cleanup(self) -> None:
        """Release any game-local assets, sounds, or temporary state."""
