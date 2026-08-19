"""Money is counted in whole won only. Chapter 6 explains why."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    won: int

    def __post_init__(self) -> None:
        if not isinstance(self.won, int):
            raise TypeError("money is built from whole won only")

    def __add__(self, other: "Money") -> "Money":
        return Money(self.won + other.won)

    def __sub__(self, other: "Money") -> "Money":
        return Money(self.won - other.won)

    def __str__(self) -> str:
        return f"{self.won:,} won"
