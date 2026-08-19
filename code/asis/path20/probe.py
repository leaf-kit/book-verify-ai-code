"""두 결과를 같은 상황에 넣어 본다."""

from asis.path20.got_a import PointService
from asis.path20.got_b import use_points

svc = PointService()
print("A 처음 쓰는 사람 ", svc.use_points("u1", 100))
print("A 0포인트 사용   ", svc.use_points("u1", 0))
try:
    print("B 처음 쓰는 사람 ", use_points(0, 100))
except ValueError as e:
    print("B 처음 쓰는 사람 ", type(e).__name__, e)
try:
    use_points(500, 0)
except ValueError as e:
    print("B 0포인트 사용   ", type(e).__name__, e)
