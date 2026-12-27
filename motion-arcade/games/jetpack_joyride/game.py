"""Jetpack Joyride placeholder module.

Tracking mode: Hybrid / Pose or Hand (`HandRaiseEvent`, `JumpEvent`).
Mechanic: Hold raised hand or jump trigger to apply upward jetpack thrust.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class JetpackJoyrideGame(BaseGame):
    """Placeholder `BaseGame` implementation for Jetpack Joyride."""

    def init(self) -> None:
        """Reset player altitude, obstacle spawner, coins, distance, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game hand-raise thrust calibration cues."""
        return {
            "title": "Jetpack Joyride",
            "required_gestures": ["hand_raise", "jump"],
            "instructions": ["Raise either hand above your shoulder to test jetpack thrust."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Apply thrust from `HandRaiseEvent` or `JumpEvent` and scroll hazards."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw corridor, hazards, coins, and jetpack pilot onto `surface`."""
        _ = surface

    def cleanup(self) -> None:
        """Release Jetpack Joyride local assets."""
