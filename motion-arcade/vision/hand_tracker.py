"""MediaPipe Hands wrapper producing normalized landmarks and hand input events.

Responsible for translating raw hand landmarks into standardized events from
`core.input_events` (swipe, pinch, tap, hover, and palm-tilt/raise signals).
"""

from __future__ import annotations

from typing import Any, List, Optional, Tuple

from core.input_events import InputEvent


class HandTracker:
    """Tracks up to two hands via MediaPipe Hands (scaffold placeholder)."""

    def __init__(
        self,
        max_num_hands: int = 2,
        min_detection_confidence: float = 0.6,
        min_tracking_confidence: float = 0.6,
        pinch_threshold: float = 0.05,
        swipe_velocity_threshold: float = 1.25,
    ) -> None:
        self.max_num_hands = max_num_hands
        self.min_detection_confidence = min_detection_confidence
        self.min_tracking_confidence = min_tracking_confidence
        self.pinch_threshold = pinch_threshold
        self.swipe_velocity_threshold = swipe_velocity_threshold
        self._hands: Any = None

    def initialize(self) -> None:
        """Lazily initialize the MediaPipe Hands backend when tracking starts."""
        import mediapipe as mp  # type: ignore[import-not-found]

        self._hands = mp.solutions.hands.Hands(
            max_num_hands=self.max_num_hands,
            min_detection_confidence=self.min_detection_confidence,
            min_tracking_confidence=self.min_tracking_confidence,
        )

    def process(self, frame: Any, timestamp: float = 0.0) -> Tuple[Any, List[InputEvent]]:
        """Process a BGR video frame and return `(raw_landmarks, events)`.

        Args:
            frame: Latest camera frame from `CameraStream`.
            timestamp: Monotonic frame timestamp in seconds.

        Returns:
            Tuple of raw MediaPipe hand landmarks (or None) and normalized events.
        """
        _ = (frame, timestamp)
        return None, []

    def close(self) -> None:
        """Release underlying MediaPipe resources."""
        if self._hands is not None:
            self._hands.close()
            self._hands = None
