"""Dynamic discovery and loading for isolated game modules under `games/`.

Scans `games/<game_name>/manifest.json`, skips underscore-prefixed folders
such as `_template`, and dynamically loads each game's `BaseGame` subclass
without requiring manual registration in central code.
"""

from __future__ import annotations

import importlib
import inspect
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Type

from core.base_game import BaseGame
from core.input_events import TrackingMode

DEFAULT_GAMES_DIR: Path = Path(__file__).resolve().parent.parent / "games"


@dataclass(slots=True)
class GameMetadata:
    """Normalized metadata parsed from a game's `manifest.json`."""

    game_id: str
    name: str
    description: str
    tracking_mode: TrackingMode
    required_gestures: List[str] = field(default_factory=list)
    instructions: List[str] = field(default_factory=list)
    status: str = "placeholder"
    entry_class: str = ""
    path: Path = field(default_factory=Path)


class GameRegistry:
    """Auto-discovers games inside `games/` and resolves their `BaseGame` class."""

    def __init__(self, games_dir: Path | None = None) -> None:
        self.games_dir = games_dir or DEFAULT_GAMES_DIR
        self._catalog: Dict[str, GameMetadata] = {}

    def discover(self) -> Dict[str, GameMetadata]:
        """Scan `games_dir` for valid game folders containing `manifest.json`."""
        discovered: Dict[str, GameMetadata] = {}
        if not self.games_dir.exists():
            self._catalog = discovered
            return discovered

        for entry in sorted(self.games_dir.iterdir()):
            if not entry.is_dir():
                continue
            if entry.name.startswith("_") or entry.name.startswith("."):
                continue
            manifest_path = entry / "manifest.json"
            if not manifest_path.is_file():
                continue

            with manifest_path.open("r", encoding="utf-8") as handle:
                raw = json.load(handle)

            metadata = GameMetadata(
                game_id=raw.get("id", entry.name),
                name=raw.get("name", entry.name.replace("_", " ").title()),
                description=raw.get("description", ""),
                tracking_mode=TrackingMode(raw.get("tracking_mode", "hand")),
                required_gestures=list(raw.get("required_gestures", [])),
                instructions=list(raw.get("instructions", [])),
                status=raw.get("status", "placeholder"),
                entry_class=raw.get("entry_class", ""),
                path=entry,
            )
            discovered[metadata.game_id] = metadata

        self._catalog = discovered
        return dict(discovered)

    def get(self, game_id: str) -> GameMetadata:
        """Return discovered metadata for `game_id`."""
        if not self._catalog:
            self.discover()
        return self._catalog[game_id]

    def load_game_class(self, game_id: str) -> Type[BaseGame]:
        """Dynamically import `games.<game_id>.game` and return its `BaseGame` subclass."""
        metadata = self.get(game_id)
        module_name = f"games.{metadata.path.name}.game"
        module = importlib.import_module(module_name)

        if metadata.entry_class:
            cls = getattr(module, metadata.entry_class)
            if inspect.isclass(cls) and issubclass(cls, BaseGame) and cls is not BaseGame:
                return cls

        for _, obj in inspect.getmembers(module, inspect.isclass):
            if (
                issubclass(obj, BaseGame)
                and obj is not BaseGame
                and obj.__module__ == module.__name__
            ):
                return obj

        raise LookupError(f"No BaseGame subclass found in module '{module_name}'.")
