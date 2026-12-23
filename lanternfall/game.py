"""The whole game for now: the map, the player, drawing and the loop that reads keys."""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from typing import TextIO

WIDTH = 40
HEIGHT = 20
WALL = "#"
FLOOR = "."
PLAYER = "@"
MOVES = {"w": (0, -1), "a": (-1, 0), "s": (0, 1), "d": (1, 0)}
KEY_HINTS = ("move: w a s d, then Enter", "quit: q", "help: ?")


def starting_map() -> list[str]:
    """A walled room with an opening in its west and east walls, on the row the player starts on."""
    rows = [WALL * WIDTH]
    for y in range(1, HEIGHT - 1):
        edge = FLOOR if y == HEIGHT // 2 else WALL
        rows.append(edge + FLOOR * (WIDTH - 2) + edge)
    rows.append(WALL * WIDTH)
    return rows


@dataclass
class Game:
    rows: list[str] = field(default_factory=starting_map)
    x: int = 1
    y: int = HEIGHT // 2
    turns: int = 0

    def step(self, key: str) -> None:
        """Move one tile for a movement key. A wall stops the move and costs no turn."""
        dx, dy = MOVES[key]
        if self.rows[self.y + dy][self.x + dx] != WALL:
            self.x += dx
            self.y += dy
            self.turns += 1

    def draw(self) -> str:
        lines = []
        for y, row in enumerate(self.rows):
            if y == self.y:
                cells = list(row)
                cells[self.x] = PLAYER
                row = "".join(cells)
            lines.append(row)
        lines.append("   ".join((f"turn {self.turns}", *KEY_HINTS)))
        return "\n".join(lines)


def main(keys: TextIO | None = None, out: TextIO | None = None) -> int:
    """Play until q or the end of input. Keys come a line at a time, so a session can be piped in."""
    keys = keys or sys.stdin
    out = out or sys.stdout
    game = Game()
    print(game.draw(), file=out)
    for line in keys:
        line = line.strip().lower()
        for key in line:
            if key == "q":
                return 0
            if key in MOVES:
                game.step(key)
        print("\n".join(("Keys", *KEY_HINTS)) if "?" in line else game.draw(), file=out)
    return 0
