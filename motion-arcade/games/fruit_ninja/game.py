"""Fruit Ninja placeholder module.

Tracking mode: Hand (`SwipeEvent`).
Mechanic: Velocity-based swipe slicing across spawned fruit trajectories.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class FruitNinjaGame(BaseGame):
    """Placeholder `BaseGame` implementation for Fruit Ninja."""

    def init(self) -> None:
        """Reset fruit spawner, blade trail, lives, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game swipe calibration cues."""
        return {
            "title": "Fruit Ninja",
            "required_gestures": ["swipe"],
            "instructions": ["Sweep your hand quickly left or right to practice slicing."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Handle `SwipeEvent` trajectories and update fruit physics (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw fruit, bombs, and blade trail onto `surface` (placeholder)."""
        _ = surface

    def cleanup(self) -> None:
        """Release Fruit Ninja local assets."""
