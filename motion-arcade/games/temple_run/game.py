"""Temple Run placeholder module.

Tracking mode: Pose (`LeanEvent`, `LaneShiftEvent`, `JumpEvent`, `CrouchEvent`).
Mechanic: Turn/lean steering with jump and slide obstacle avoidance.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class TempleRunGame(BaseGame):
    """Placeholder `BaseGame` implementation for Temple Run."""

    def init(self) -> None:
        """Reset path segments, turn queue, runner speed, coins, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game turn, jump, and slide calibration cues."""
        return {
            "title": "Temple Run",
            "required_gestures": ["lean", "lane_shift", "jump", "crouch"],
            "instructions": [
                "Practice leaning left/right and triggering a quick turn.",
                "Test one jump and one crouch slide to finish calibration.",
            ],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Handle turn, lean, jump, and slide events along the path (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw path segments, obstacles, coins, and runner onto `surface`."""
        _ = surface

    def cleanup(self) -> None:
        """Release Temple Run local assets."""
