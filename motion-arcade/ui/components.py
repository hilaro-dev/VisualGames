"""Reusable flat UI widgets shared by the launcher and tutorial screens.

Defines minimal placeholder components (`Button`, `NavBar`, `GameCard`, and
`GestureIndicator`) decoupled from any specific rendering backend until the
pygame layer is implemented.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, List, Optional, Tuple

from core.game_registry import GameMetadata
from ui.theme import ThemeTokens


@dataclass(slots=True)
class Button:
    """Flat solid button widget with label, bounds, and click callback."""

    label: str
    rect: Tuple[int, int, int, int] = (0, 0, 140, 40)
    on_click: Optional[Callable[[], None]] = None
    enabled: bool = True
    variant: str = "primary"

    def render(self, surface: Any, theme: ThemeTokens) -> None:
        """Draw the button onto `surface` using `theme` tokens (placeholder)."""
        _ = (surface, theme)

    def handle_click(self, pos: Tuple[int, int]) -> bool:
        """Invoke `on_click` when enabled and `pos` falls inside `rect`."""
        x, y, w, h = self.rect
        if self.enabled and x <= pos[0] <= x + w and y <= pos[1] <= y + h:
            if self.on_click is not None:
                self.on_click()
            return True
        return False


@dataclass(slots=True)
class NavBar:
    """Top or side navigation bar holding tabs, tracking filter, and theme toggle."""

    items: List[str] = field(default_factory=lambda: ["All Games", "Hand", "Pose", "Hybrid"])
    active_item: str = "All Games"
    orientation: str = "top"  # "top" or "side"
    on_select: Optional[Callable[[str], None]] = None
    on_toggle_theme: Optional[Callable[[], None]] = None

    def render(self, surface: Any, theme: ThemeTokens) -> None:
        """Draw the navigation bar onto `surface` using `theme` tokens (placeholder)."""
        _ = (surface, theme)


@dataclass(slots=True)
class GameCard:
    """Card widget representing a discovered game inside the launcher grid."""

    metadata: GameMetadata
    rect: Tuple[int, int, int, int] = (0, 0, 260, 180)
    on_select: Optional[Callable[[str], None]] = None

    def render(self, surface: Any, theme: ThemeTokens) -> None:
        """Draw game title, tracking badge, and description (placeholder)."""
        _ = (surface, theme)


@dataclass(slots=True)
class GestureIndicator:
    """Checklist pill showing whether a required tutorial gesture was detected."""

    gesture_name: str
    description: str = ""
    detected: bool = False

    def render(self, surface: Any, theme: ThemeTokens) -> None:
        """Draw the gesture readiness indicator onto `surface` (placeholder)."""
        _ = (surface, theme)
