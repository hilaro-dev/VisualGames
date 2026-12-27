"""Cut the Rope placeholder module.

Tracking mode: Hand (`SwipeEvent`, `PinchEvent`).
Mechanic: Pinch/swipe rope cutting and pendulum trajectory control.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class CutTheRopeGame(BaseGame):
    """Placeholder `BaseGame` implementation for Cut the Rope."""

    def init(self) -> None:
        """Reset level ropes, candy pendulum state, stars, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game rope-cutting gesture cues."""
        return {
            "title": "Cut the Rope",
            "required_gestures": ["swipe", "pinch"],
            "instructions": ["Perform a short swipe and a thumb-index pinch to calibrate."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Handle cutting events and advance pendulum physics (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw ropes, candy, stars, and target onto `surface` (placeholder)."""
        _ = surface

    def cleanup(self) -> None:
        """Release Cut the Rope local assets."""
