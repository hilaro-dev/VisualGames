"""Angry Birds placeholder module.

Tracking mode: Hand (`PinchEvent`, `HoverEvent`).
Mechanic: Pinch-drag slingshot aiming and release launch physics.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class AngryBirdsGame(BaseGame):
    """Placeholder `BaseGame` implementation for Angry Birds."""

    def init(self) -> None:
        """Reset slingshot state, projectile queue, destructible blocks, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game pinch-and-release aiming cues."""
        return {
            "title": "Angry Birds",
            "required_gestures": ["pinch", "hover"],
            "instructions": ["Pinch to grab, pull gently, and open your fingers to release."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Handle slingshot pinch/release events and projectile physics (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw slingshot, trajectory arc, blocks, and targets onto `surface`."""
        _ = surface

    def cleanup(self) -> None:
        """Release Angry Birds local assets."""
