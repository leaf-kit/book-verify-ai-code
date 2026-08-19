"""돈은 정수 원 단위로만 센다. 이유는 관문 06에서 다룬다."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    won: int

    def __post_init__(self) -> None:
        if not isinstance(self.won, int):
            raise TypeError("돈은 정수 원 단위로만 만든다")

    def __add__(self, other: "Money") -> "Money":
        return Money(self.won + other.won)

    def __sub__(self, other: "Money") -> "Money":
        return Money(self.won - other.won)

    def __str__(self) -> str:
        return f"{self.won:,}원"
