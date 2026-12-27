"""Plants vs. Zombies placeholder module.

Tracking mode: Hand (`HoverEvent`, `PinchEvent`).
Mechanic: Hover cursor navigation and pinch selection for sun collection and planting.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class PlantsVsZombiesGame(BaseGame):
    """Placeholder `BaseGame` implementation for Plants vs. Zombies."""

    def init(self) -> None:
        """Reset lawn grid, sun economy, wave scheduler, plants, and zombies."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game hover and pinch calibration cues."""
        return {
            "title": "Plants vs. Zombies",
            "required_gestures": ["hover", "pinch"],
            "instructions": ["Move the cursor across the frame and pinch to confirm selection."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Handle hover cursor positioning, sun collection, and plant placement."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw lawn grid, seed bar, plants, projectiles, and zombies."""
        _ = surface

    def cleanup(self) -> None:
        """Release Plants vs. Zombies local assets."""
