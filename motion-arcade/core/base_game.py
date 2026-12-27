"""Abstract base contract implemented by every MotionArcade game.

Each game lives strictly inside `games/<game_name>/` and subclasses `BaseGame`
so the launcher, tutorial screen, and main loop can drive any game uniformly.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, Optional, Sequence

if TYPE_CHECKING:
    from core.game_registry import GameMetadata
    from core.input_events import InputEvent


class BaseGame(ABC):
    """Lifecycle interface required for all MotionArcade game modules.

    Lifecycle order enforced by the application:
    1. `tutorial()` — called while the user completes the pre-game overlay.
    2. `init()` — called once before gameplay begins.
    3. `update(dt, events)` / `render(surface)` — called every frame.
    4. `cleanup()` — called when leaving the game or shutting down.
    """

    def __init__(self, metadata: Optional[GameMetadata] = None) -> None:
        self._metadata = metadata
        self.score: int = 0
        self.is_game_over: bool = False

    @property
    def metadata(self) -> Optional[GameMetadata]:
        """Metadata parsed from the game's `manifest.json`, if provided."""
        return self._metadata

    @abstractmethod
    def init(self) -> None:
        """Initialize or reset game entities, timers, and score before play."""

    @abstractmethod
    def tutorial(self) -> dict[str, Any]:
        """Return tutorial/calibration cues displayed before gameplay starts."""

    @abstractmethod
    def update(self, dt: float, events: Sequence[InputEvent]) -> None:
        """Advance game simulation by `dt` seconds using normalized input events."""

    @abstractmethod
    def render(self, surface: Any) -> None:
        """Draw the current game frame onto the target rendering surface."""

    @abstractmethod
    def cleanup(self) -> None:
        """Release game-local resources (audio, textures, timers) on exit."""
