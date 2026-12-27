"""Central launcher hub view for MotionArcade.

Displays top/side navigation, a light/dark theme toggle, tracking-mode filters,
and a grid of `GameCard` entries auto-discovered by `GameRegistry`.
"""

from __future__ import annotations

from typing import Any, Callable, List, Optional, Sequence

from core.game_registry import GameMetadata
from ui.components import GameCard, NavBar
from ui.theme import ThemeManager


class LauncherView:
    """Main hub screen where users browse and select games to play."""

    def __init__(
        self,
        games: Sequence[GameMetadata],
        theme_manager: ThemeManager,
        on_select_game: Optional[Callable[[str], None]] = None,
    ) -> None:
        self.games: List[GameMetadata] = list(games)
        self.theme_manager = theme_manager
        self.on_select_game = on_select_game
        self.active_filter: str = "all"

        self.nav_bar = NavBar(
            on_select=self.set_filter,
            on_toggle_theme=self.theme_manager.toggle,
        )
        self.cards: List[GameCard] = [
            GameCard(metadata=meta, on_select=self.select_game)
            for meta in self.games
        ]

    def set_filter(self, filter_label: str) -> None:
        """Filter the visible game cards by tracking mode (`all`, `hand`, `pose`, `hybrid`)."""
        normalized = filter_label.strip().lower()
        if "hand" in normalized:
            self.active_filter = "hand"
        elif "pose" in normalized:
            self.active_filter = "pose"
        elif "hybrid" in normalized:
            self.active_filter = "hybrid"
        else:
            self.active_filter = "all"

    def visible_games(self) -> List[GameMetadata]:
        """Return games matching the currently active navigation filter."""
        if self.active_filter == "all":
            return list(self.games)
        return [
            game for game in self.games
            if game.tracking_mode.value == self.active_filter
        ]

    def select_game(self, game_id: str) -> None:
        """Notify the application shell that a game card was selected."""
        if self.on_select_game is not None:
            self.on_select_game(game_id)

    def update(self, dt: float) -> None:
        """Advance launcher UI transitions/animations (placeholder)."""
        _ = dt

    def render(self, surface: Any) -> None:
        """Render the navigation bar, theme toggle, and game grid (placeholder)."""
        theme = self.theme_manager.tokens
        self.nav_bar.render(surface, theme)
        for card in self.cards:
            card.render(surface, theme)
