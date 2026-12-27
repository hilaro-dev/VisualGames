"""Standardized input event dataclasses produced by the vision trackers.

Games consume these normalized, tracker-agnostic events inside
`BaseGame.update(dt, events)` so gameplay code never depends directly on
MediaPipe or OpenCV internals.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Tuple


class TrackingMode(str, Enum):
    """Tracking pipeline required by a game."""

    HAND = "hand"
    POSE = "pose"
    HYBRID = "hybrid"


@dataclass(slots=True)
class InputEvent:
    """Base dataclass for all normalized gesture and body-tracking events."""

    timestamp: float = 0.0
    source: str = "system"
    confidence: float = 1.0


@dataclass(slots=True)
class SwipeEvent(InputEvent):
    """Velocity-based swipe gesture (used by Fruit Ninja, Cut the Rope, Paper Toss)."""

    start_pos: Tuple[float, float] = (0.0, 0.0)
    end_pos: Tuple[float, float] = (0.0, 0.0)
    velocity: Tuple[float, float] = (0.0, 0.0)
    hand_label: str = "right"


@dataclass(slots=True)
class PinchEvent(InputEvent):
    """Thumb-index pinch state change or continuous hold (Angry Birds, PvZ, Cut the Rope)."""

    position: Tuple[float, float] = (0.0, 0.0)
    distance: float = 0.0
    active: bool = False
    hand_label: str = "right"


@dataclass(slots=True)
class TapEvent(InputEvent):
    """Fast index-finger tap/poke gesture (Ant Smasher, UI selection)."""

    position: Tuple[float, float] = (0.0, 0.0)
    velocity_z: float = 0.0
    hand_label: str = "right"


@dataclass(slots=True)
class HoverEvent(InputEvent):
    """Continuous normalized pointer position from a tracked landmark (PvZ, UI)."""

    position: Tuple[float, float] = (0.0, 0.0)
    hand_label: str = "right"


@dataclass(slots=True)
class JumpEvent(InputEvent):
    """Vertical upward body impulse detected from pose landmarks."""

    peak_height_delta: float = 0.0
    velocity_y: float = 0.0


@dataclass(slots=True)
class CrouchEvent(InputEvent):
    """Crouch or slide posture detected from pose landmarks."""

    depth_delta: float = 0.0
    active: bool = False


@dataclass(slots=True)
class LeanEvent(InputEvent):
    """Lateral torso lean or palm tilt normalized to [-1.0, 1.0]."""

    amount: float = 0.0


@dataclass(slots=True)
class LaneShiftEvent(InputEvent):
    """Discrete lateral lane transition (left/right) for runner games."""

    direction: str = "left"  # "left" or "right"
    displacement: float = 0.0


@dataclass(slots=True)
class HandRaiseEvent(InputEvent):
    """Sustained raised-hand signal used for thrust or confirmation gestures."""

    hand_label: str = "right"
    height_above_shoulder: float = 0.0
    active: bool = False


@dataclass(slots=True)
class PoseSnapshot(InputEvent):
    """Full normalized landmark vector snapshot for pose-matching games (Just Dance)."""

    landmarks: Dict[str, Tuple[float, float, float]] = field(default_factory=dict)
