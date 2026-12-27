"""Subway Surfers placeholder module.

Tracking mode: Pose (`LaneShiftEvent`, `JumpEvent`, `CrouchEvent`).
Mechanic: Three-lane endless runner driven by full-body pose movements.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class SubwaySurfersGame(BaseGame):
    """Placeholder `BaseGame` implementation for Subway Surfers."""

    def init(self) -> None:
        """Reset lane index, runner state, obstacle spawner, coins, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game full-body runner calibration cues."""
        return {
            "title": "Subway Surfers",
            "required_gestures": ["lane_shift", "jump", "crouch"],
            "instructions": [
                "Step left and right to calibrate lane shifts.",
                "Jump and crouch once to lock your vertical thresholds.",
            ],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Handle lane shifts, jumps, crouches, and track scrolling (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw three-lane track, obstacles, coins, and runner onto `surface`."""
        _ = surface

    def cleanup(self) -> None:
        """Release Subway Surfers local assets."""
