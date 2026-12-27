"""Clean skeleton and hand overlay renderer for tutorial and debug HUD views.

Draws crisp, readable joint landmarks, gesture guides, and readiness indicators
on top of the live camera feed without cluttering the screen.
"""

from __future__ import annotations

from typing import Any, Optional, Sequence


class VisionVisualizer:
    """Renders MediaPipe hand/pose overlays and calibration guides (placeholder)."""

    def __init__(self, show_debug_metrics: bool = False) -> None:
        self.show_debug_metrics = show_debug_metrics

    def draw_hands(self, frame: Any, hand_landmarks: Any) -> Any:
        """Draw clean hand landmark nodes and connections onto `frame`."""
        _ = hand_landmarks
        return frame

    def draw_pose(self, frame: Any, pose_landmarks: Any) -> Any:
        """Draw a simplified full-body skeleton overlay onto `frame`."""
        _ = pose_landmarks
        return frame

    def draw_gesture_guide(
        self,
        frame: Any,
        required_gestures: Sequence[str],
        matched_gestures: Optional[Sequence[str]] = None,
    ) -> Any:
        """Overlay tutorial target zones and matched gesture cues on `frame`."""
        _ = (required_gestures, matched_gestures)
        return frame
