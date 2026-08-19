"""팀 지표 둘. 사람에게 안 붙고 흐름에 붙는 것만 센다."""

import json
from pathlib import Path

LOG = Path(__file__).parent / "reviews.json"


def load() -> list[dict]:
    return json.loads(LOG.read_text(encoding="utf-8"))


def roundtrips(reviews: list[dict]) -> float:
    """올린 뒤 다시 올리기까지 몇 번 오갔는가. 준비가 덜 되면 올라간다."""
    counts = [review["pushes"] - 1 for review in reviews]
    return sum(counts) / len(counts)


def revert_ratio(reviews: list[dict]) -> float:
    """병합한 뒤 되돌린 비율. 리뷰가 못 잡은 것이 여기 남는다."""
    merged = [review for review in reviews if review["merged"]]
    reverted = [review for review in merged if review["reverted"]]
    return len(reverted) / len(merged)


def main() -> None:
    reviews = load()
    print(f"변경 {len(reviews)}건")
    print(f"평균 왕복  {roundtrips(reviews):.1f}회")
    print(f"되돌린 비율 {revert_ratio(reviews):.0%}")


if __name__ == "__main__":
    main()
