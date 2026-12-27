"""Just Dance placeholder module (future feature).

Tracking mode: Pose (`PoseSnapshot`).
Mechanic: Cosine-similarity matching between live normalized pose vectors and a
chorographed beat timeline.
"""

from __future__ import annotations

from typing import Any, Sequence

from core.base_game import BaseGame
from core.input_events import InputEvent


class JustDanceGame(BaseGame):
    """Placeholder `BaseGame` implementation for Just Dance."""

    def init(self) -> None:
        """Reset beat timeline clock, pose-matching combo, and score."""
        self.score = 0
        self.is_game_over = False

    def tutorial(self) -> dict[str, Any]:
        """Return pre-game full-body framing calibration cues."""
        return {
            "title": "Just Dance",
            "required_gestures": ["pose_snapshot"],
            "instructions": ["Stand back so your full body fits inside the live camera guide."],
        }

    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Compare incoming `PoseSnapshot` vectors against the beat timeline (placeholder)."""
        _ = (dt, events)

    def render(self, surface: Any) -> None:
        """Draw target pose silhouettes, beat bar, and match feedback (placeholder)."""
        _ = surface

    def cleanup(self) -> None:
        """Release Just Dance audio and choreography assets."""
