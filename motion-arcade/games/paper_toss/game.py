"""Paper Toss placeholder module.

Tracking mode: Hand (`SwipeEvent`).
Mechanic: Upward flick/throw velocity vector with wind drift and bin collision.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class PaperTossGame(BaseGame):
    """Placeholder `BaseGame` implementation for Paper Toss."""

    def init(self) -> None:
        """Reset wind vector, paper ball state, streak counter, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game upward flick calibration cues."""
        return {
            "title": "Paper Toss",
            "required_gestures": ["swipe"],
            "instructions": ["Perform an upward flick motion to calibrate throw speed."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Consume upward `SwipeEvent` vectors and simulate projectile flight."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw office backdrop, wind indicator, bin, and paper ball."""
        _ = surface

    def cleanup(self) -> None:
        """Release Paper Toss local assets."""
