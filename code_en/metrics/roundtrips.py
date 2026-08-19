"""Two team numbers. Only the ones that attach to the flow, not to a person."""

import json
from pathlib import Path

LOG = Path(__file__).parent / "reviews.json"


def load() -> list[dict]:
    return json.loads(LOG.read_text(encoding="utf-8"))


def roundtrips(reviews: list[dict]) -> float:
    """How many times a change went back and forth. Poor prep pushes this up."""
    counts = [review["pushes"] - 1 for review in reviews]
    return sum(counts) / len(counts)


def revert_ratio(reviews: list[dict]) -> float:
    """Share of merged changes later reverted. What review missed lands here."""
    merged = [review for review in reviews if review["merged"]]
    reverted = [review for review in merged if review["reverted"]]
    return len(reverted) / len(merged)


def main() -> None:
    reviews = load()
    print(f"changes {len(reviews)}")
    print(f"average roundtrips  {roundtrips(reviews):.1f}")
    print(f"reverted share      {revert_ratio(reviews):.0%}")


if __name__ == "__main__":
    main()
