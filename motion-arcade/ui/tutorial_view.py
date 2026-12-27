"""Mandatory pre-game 'How to Play' calibration and tutorial screen.

Displays the active game's required gestures or body poses overlaid on the live
webcam feed and gates gameplay behind a readiness check before transitioning
from `TUTORIAL` to `PLAYING`.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional, Sequence

from core.game_registry import GameMetadata
from core.input_events import InputEvent
from ui.components import Button, GestureIndicator
from ui.theme import ThemeManager
from vision.visualizer import VisionVisualizer


class TutorialView:
    """Pre-game overlay verifying live camera framing and required gestures."""

    def __init__(
        self,
        theme_manager: ThemeManager,
        visualizer: VisionVisualizer,
        on_ready: Optional[Callable[[], None]] = None,
        on_cancel: Optional[Callable[[], None]] = None,
    ) -> None:
        self.theme_manager = theme_manager
        self.visualizer = visualizer
        self.on_ready = on_ready
        self.on_cancel = on_cancel

        self.active_game: Optional[GameMetadata] = None
        self.indicators: List[GestureIndicator] = []
        self.instructions: List[str] = []
        self.camera_ready: bool = False
        self.calibration_state: Dict[str, bool] = {}

        self.start_button = Button(label="Start Game", on_click=self.confirm_ready, enabled=False)
        self.back_button = Button(label="Back to Arcade", on_click=self.cancel, variant="secondary")

    def bind_game(self, metadata: GameMetadata) -> None:
        """Bind a selected game's manifest cues to the tutorial checklist."""
        self.active_game = metadata
        self.instructions = list(metadata.instructions)
        self.indicators = [
            GestureIndicator(gesture_name=gesture, detected=False)
            for gesture in metadata.required_gestures
        ]
        self.calibration_state = {gesture: False for gesture in metadata.required_gestures}
        self.camera_ready = False
        self.start_button.enabled = False

    @property
    def is_calibrated(self) -> bool:
        """Return True when the camera is ready and all required gestures matched."""
        return self.camera_ready and all(self.calibration_state.values())

    def update(self, dt: float, events: Sequence[InputEvent], camera_ready: bool = False) -> None:
        """Update gesture checklist readiness from live vision events (placeholder)."""
        _ = (dt, events)
        self.camera_ready = camera_ready
        self.start_button.enabled = self.is_calibrated

    def confirm_ready(self) -> None:
        """Invoke `on_ready` to transition into gameplay once ready."""
        if self.on_ready is not None:
            self.on_ready()

    def cancel(self) -> None:
        """Invoke `on_cancel` to return to the launcher hub."""
        if self.on_cancel is not None:
            self.on_cancel()

    def render(self, surface: Any, camera_frame: Any = None) -> None:
        """Render the live camera preview, skeleton overlay, and gesture guide."""
        theme = self.theme_manager.tokens
        if camera_frame is not None and self.active_game is not None:
            matched = [name for name, ok in self.calibration_state.items() if ok]
            self.visualizer.draw_gesture_guide(
                camera_frame,
                required_gestures=self.active_game.required_gestures,
                matched_gestures=matched,
            )
        for indicator in self.indicators:
            indicator.render(surface, theme)
        self.start_button.render(surface, theme)
        self.back_button.render(surface, theme)
