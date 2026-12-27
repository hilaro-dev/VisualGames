"""Application state machine for MotionArcade.

Enforces the mandatory pre-game flow:
    LAUNCHER -> TUTORIAL -> PLAYING -> GAME_OVER
Direct `LAUNCHER -> PLAYING` transitions are intentionally disallowed so every
game shows its live-camera calibration/tutorial screen before play begins.
"""

from __future__ import annotations

from enum import Enum
from typing import Callable, Dict, List, Set


class AppState(str, Enum):
    """Top-level screen states managed by the arcade shell."""

    LAUNCHER = "LAUNCHER"
    TUTORIAL = "TUTORIAL"
    PLAYING = "PLAYING"
    GAME_OVER = "GAME_OVER"


ALLOWED_TRANSITIONS: Dict[AppState, Set[AppState]] = {
    AppState.LAUNCHER: {AppState.TUTORIAL},
    AppState.TUTORIAL: {AppState.PLAYING, AppState.LAUNCHER},
    AppState.PLAYING: {AppState.GAME_OVER, AppState.TUTORIAL, AppState.LAUNCHER},
    AppState.GAME_OVER: {AppState.PLAYING, AppState.TUTORIAL, AppState.LAUNCHER},
}

StateListener = Callable[[AppState, AppState], None]


class StateManager:
    """Tracks the active `AppState` and validates every transition."""

    def __init__(self, initial_state: AppState = AppState.LAUNCHER) -> None:
        self._state: AppState = initial_state
        self._listeners: List[StateListener] = []

    @property
    def current_state(self) -> AppState:
        """Return the currently active application state."""
        return self._state

    def can_transition(self, target: AppState) -> bool:
        """Return True if transitioning from the current state to `target` is valid."""
        return target in ALLOWED_TRANSITIONS.get(self._state, set())

    def add_listener(self, listener: StateListener) -> None:
        """Register a callback invoked as `listener(old_state, new_state)`."""
        self._listeners.append(listener)

    def transition(self, target: AppState) -> AppState:
        """Transition to `target`, raising `ValueError` on disallowed jumps."""
        if not self.can_transition(target):
            raise ValueError(
                f"Invalid state transition: {self._state.value} -> {target.value}. "
                "Mandatory flow is LAUNCHER -> TUTORIAL -> PLAYING -> GAME_OVER."
            )
        previous = self._state
        self._state = target
        for listener in self._listeners:
            listener(previous, target)
        return self._state
