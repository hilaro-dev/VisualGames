"""Doodle Jump placeholder module.

Tracking mode: Hybrid / Pose or Hand (`LeanEvent`, optional `JumpEvent`).
Mechanic: Lateral lean or palm tilt steering across vertical platforms.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class DoodleJumpGame(BaseGame):
    """Placeholder `BaseGame` implementation for Doodle Jump."""

    def init(self) -> None:
        """Reset player position, platform generator, camera height, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game lateral lean and optional jump cues."""
        return {
            "title": "Doodle Jump",
            "required_gestures": ["lean", "jump"],
            "instructions": ["Lean left and right gently, or try a small hop to boost."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Apply `LeanEvent` steering and optional `JumpEvent` boosts (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw platforms, player sprite, and height HUD onto `surface`."""
        _ = surface

    def cleanup(self) -> None:
        """Release Doodle Jump local assets."""
