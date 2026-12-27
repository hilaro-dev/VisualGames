"""Core abstractions for MotionArcade.

Provides the base game interface, application state machine, dynamic game
registry, and standardized gesture/pose input event dataclasses.
"""

from core.base_game import BaseGame
from core.game_registry import GameMetadata, GameRegistry
from core.input_events import (
    CrouchEvent,
    HandRaiseEvent,
    HoverEvent,
    InputEvent,
    JumpEvent,
    LaneShiftEvent,
    LeanEvent,
    PinchEvent,
    PoseSnapshot,
    SwipeEvent,
    TapEvent,
    TrackingMode,
)
from core.state_manager import AppState, StateManager

__all__ = [
    "AppState",
    "BaseGame",
    "CrouchEvent",
    "GameMetadata",
    "GameRegistry",
    "HandRaiseEvent",
    "HoverEvent",
    "InputEvent",
    "JumpEvent",
    "LaneShiftEvent",
    "LeanEvent",
    "PinchEvent",
    "PoseSnapshot",
    "StateManager",
    "SwipeEvent",
    "TapEvent",
    "TrackingMode",
]
