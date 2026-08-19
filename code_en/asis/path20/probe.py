"""Puts both results into the same situation."""

from asis.path20.got_a import PointService
from asis.path20.got_b import use_points

svc = PointService()
print("A first-time user ", svc.use_points("u1", 100))
print("A spending zero   ", svc.use_points("u1", 0))
try:
    print("B first-time user ", use_points(0, 100))
except ValueError as e:
    print("B first-time user ", type(e).__name__, e)
try:
    use_points(500, 0)
except ValueError as e:
    print("B spending zero   ", type(e).__name__, e)
