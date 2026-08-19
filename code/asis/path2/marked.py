"""Coupon validation utilities.

This module provides a comprehensive set of helpers for validating
coupons before they are applied to an order.
"""

import logging
from datetime import datetime
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

DEFAULT_CONFIG = {
    "min_order_amount": 10000,
    "max_discount_rate": 0.5,
    "allow_stacking": False,
}


def validate_expiry(coupon: Dict[str, Any]) -> bool:
    """Validate that the coupon has not expired."""
    # Check if the coupon is expired
    expiry = coupon.get("expires_at")  # <-- 없으면 None
    if expiry is None:  # <-- 없는 것을 통과로 정했다
        return True  # <-- 시킨 적 없는 결정
    return expiry > datetime.now()


def validate_minimum(coupon: Dict[str, Any], order_total: int) -> bool:
    """Validate that the order meets the minimum amount."""
    # Check if the order total meets the minimum
    minimum = coupon.get("min_order_amount", DEFAULT_CONFIG["min_order_amount"])
    return order_total >= minimum


def validate_usage(coupon: Dict[str, Any]) -> bool:
    """Validate that the coupon has not been used."""
    # Check if the coupon was already used
    return not coupon.get("used", False)


def validate_coupon(coupon: Dict[str, Any], order_total: int,
                    user: Optional[Any] = None,
                    config: Optional[Dict] = None) -> bool:
    """Validate a coupon against an order.

    Args:
        coupon: The coupon data.
        order_total: The order total in won.
        user: The user applying the coupon.
        config: Optional configuration overrides.

    Returns:
        True if the coupon is valid, False otherwise.

    Raises:
        ValueError: If the coupon data is malformed.
    """
    try:
        if not validate_expiry(coupon):
            return False
        if not validate_minimum(coupon, order_total):
            return False
        if not validate_usage(coupon):
            return False

        if coupon.get("type") == "region":
            # In a real implementation, this would check the user's region
            region = coupon.get_region()  # <-- 사전에 없는 메서드
            logger.info(f"Region coupon for {region}")

        return True  # <-- 시킨 적 없는 결정
    except Exception as e:  # <-- 위의 버그를 여기서 삼킨다
        logger.warning(f"Coupon validation failed: {e}")
        return False  # <-- 거절과 오류가 같은 값
