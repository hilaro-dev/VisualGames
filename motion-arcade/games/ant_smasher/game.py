"""Ant Smasher placeholder module.

Tracking mode: Hand (`TapEvent`, `HoverEvent`).
Mechanic: Fast index-finger tap collision against moving entities.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class AntSmasherGame(BaseGame):
    """Placeholder `BaseGame` implementation for Ant Smasher."""

    def init(self) -> None:
        """Reset entity spawner, remaining lives, wave speed, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game tap calibration cues."""
        return {
            "title": "Ant Smasher",
            "required_gestures": ["tap", "hover"],
            "instructions": ["Point with your index finger and practice quick air-taps."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Check `TapEvent` collisions against active ants and bees (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw cursor reticle and crawling entities onto `surface` (placeholder)."""
        _ = surface

    def cleanup(self) -> None:
        """Release Ant Smasher local assets."""
