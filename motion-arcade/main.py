"""Entry point for MotionArcade.

Initializes application settings, auto-discovers available games, wires up the
vision trackers, state manager, and UI views, and hosts the main arcade loop.
"""

from __future__ import annotations

from typing import Optional

from config.settings import AppSettings, load_settings
from core.base_game import BaseGame
from core.game_registry import GameMetadata, GameRegistry
from core.state_manager import AppState, StateManager
from ui.launcher_view import LauncherView
from ui.theme import ThemeManager
from ui.tutorial_view import TutorialView
from vision.camera_stream import CameraStream
from vision.hand_tracker import HandTracker
from vision.pose_tracker import PoseTracker
from vision.visualizer import VisionVisualizer


class MotionArcadeApp:
    """Top-level coordinator connecting launcher, tutorial, vision, and games.

    Responsibilities:
    - Load `AppSettings` and user calibration thresholds.
    - Discover games via `GameRegistry`.
    - Enforce `LAUNCHER -> TUTORIAL -> PLAYING -> GAME_OVER` via `StateManager`.
    - Own the main frame loop once runtime dependencies (`pygame`, `cv2`,
      `mediapipe`) are installed.
    """

    def __init__(self, settings: Optional[AppSettings] = None) -> None:
        self.settings = settings or load_settings()
        self.theme_manager = ThemeManager(initial_mode=self.settings.default_theme)
        self.state_manager = StateManager()
        self.registry = GameRegistry(games_dir=self.settings.games_dir)

        self.camera = CameraStream(
            camera_index=self.settings.camera_index,
            width=self.settings.camera_width,
            height=self.settings.camera_height,
        )
        self.hand_tracker = HandTracker()
        self.pose_tracker = PoseTracker()
        self.visualizer = VisionVisualizer()

        self.games: dict[str, GameMetadata] = self.registry.discover()
        self.active_metadata: Optional[GameMetadata] = None
        self.active_game: Optional[BaseGame] = None

        self.launcher_view = LauncherView(
            games=list(self.games.values()),
            theme_manager=self.theme_manager,
            on_select_game=self.select_game,
        )
        self.tutorial_view = TutorialView(
            theme_manager=self.theme_manager,
            visualizer=self.visualizer,
            on_ready=self.start_active_game,
            on_cancel=self.return_to_launcher,
        )

    def select_game(self, game_id: str) -> None:
        """Load the selected game and transition to the mandatory tutorial screen."""
        metadata = self.games[game_id]
        game_cls = self.registry.load_game_class(game_id)
        self.active_metadata = metadata
        self.active_game = game_cls(metadata=metadata)
        self.tutorial_view.bind_game(metadata)
        self.state_manager.transition(AppState.TUTORIAL)

    def start_active_game(self) -> None:
        """Transition from TUTORIAL to PLAYING once calibration/readiness passes."""
        if self.active_game is None:
            raise RuntimeError("No active game selected to start.")
        self.active_game.init()
        self.state_manager.transition(AppState.PLAYING)

    def return_to_launcher(self) -> None:
        """Clean up any active game session and return to the launcher hub."""
        if self.active_game is not None:
            self.active_game.cleanup()
        self.active_game = None
        self.active_metadata = None
        self.state_manager.transition(AppState.LAUNCHER)

    def run(self) -> None:
        """Start the interactive pygame/OpenCV loop (scaffold placeholder).

        Raises:
            NotImplementedError: Until the main pygame rendering loop is wired up.
        """
        raise NotImplementedError(
            "MotionArcade main loop is a scaffold placeholder. "
            "Implement pygame window initialization and frame stepping here."
        )


def main() -> None:
    """Create and launch the MotionArcade application."""
    app = MotionArcadeApp()
    app.run()


if __name__ == "__main__":
    main()
