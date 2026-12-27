"""Light and dark theme tokens and typography for MotionArcade.

Design intent:
- Crisp, flat, high-contrast surfaces in warm light and charcoal dark modes.
- Grounded solid accents (terracotta, sage/emerald, amber, rust).
- Explicitly no purple/blue gradients or neon glow effects.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True, slots=True)
class TypographyScale:
    """Standard font family and size tokens used across UI views."""

    font_family: str = "Inter"
    mono_family: str = "JetBrains Mono"
    display_size: int = 36
    title_size: int = 24
    heading_size: int = 18
    body_size: int = 15
    caption_size: int = 12


@dataclass(frozen=True, slots=True)
class ThemeTokens:
    """Color palette and spacing tokens for a single theme mode."""

    mode: str
    background: str
    surface: str
    surface_alt: str
    border: str
    text_primary: str
    text_secondary: str
    accent: str
    accent_hover: str
    accent_text: str
    success: str
    warning: str
    danger: str
    badge_hand: str
    badge_pose: str
    badge_hybrid: str
    corner_radius: int = 10
    spacing_unit: int = 8
    typography: TypographyScale = TypographyScale()


LIGHT_THEME = ThemeTokens(
    mode="light",
    background="#F7F5F0",
    surface="#FFFFFF",
    surface_alt="#EFECE5",
    border="#DCD6CA",
    text_primary="#1E1D1A",
    text_secondary="#5E5A52",
    accent="#C25934",
    accent_hover="#A84A29",
    accent_text="#FFFFFF",
    success="#2F6F4E",
    warning="#B57516",
    danger="#B43B32",
    badge_hand="#2F6F4E",
    badge_pose="#B57516",
    badge_hybrid="#7A5B3E",
)

DARK_THEME = ThemeTokens(
    mode="dark",
    background="#171715",
    surface="#21211E",
    surface_alt="#2B2A26",
    border="#3A3832",
    text_primary="#F4F1EA",
    text_secondary="#B2ACA0",
    accent="#D9734E",
    accent_hover="#E58461",
    accent_text="#171715",
    success="#5BA47A",
    warning="#D89A3C",
    danger="#D9645A",
    badge_hand="#5BA47A",
    badge_pose="#D89A3C",
    badge_hybrid="#C49A6C",
)

THEMES: Dict[str, ThemeTokens] = {
    "light": LIGHT_THEME,
    "dark": DARK_THEME,
}


class ThemeManager:
    """Holds the active `ThemeTokens` and handles light/dark toggling."""

    def __init__(self, initial_mode: str = "light") -> None:
        normalized = initial_mode if initial_mode in THEMES else "light"
        self._mode: str = normalized

    @property
    def mode(self) -> str:
        """Return the active theme mode name (`'light'` or `'dark'`)."""
        return self._mode

    @property
    def tokens(self) -> ThemeTokens:
        """Return the active `ThemeTokens` palette."""
        return THEMES[self._mode]

    def set_mode(self, mode: str) -> ThemeTokens:
        """Switch explicitly to `'light'` or `'dark'` mode."""
        if mode not in THEMES:
            raise ValueError(f"Unsupported theme mode '{mode}'. Use 'light' or 'dark'.")
        self._mode = mode
        return self.tokens

    def toggle(self) -> ThemeTokens:
        """Toggle between light and dark themes and return the new tokens."""
        self._mode = "dark" if self._mode == "light" else "light"
        return self.tokens
