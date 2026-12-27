"""Isolated game modules for MotionArcade.

Every subdirectory (except `_template`) is an independent game package discovered
automatically by `core.game_registry.GameRegistry`.

Isolation rule:
    Games must never import from sibling game packages. Place all game-specific
    logic, assets, and metadata strictly inside `games/<game_name>/`.
"""
