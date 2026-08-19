"""Exactly as received. Not one character was changed."""

from typing import Dict, Optional, Union


class ShippingFeeCalculator:
    """Calculates shipping fees based on order amount and region."""

    BASE_FEE: int = 3000
    FREE_SHIPPING_THRESHOLD: int = 50000
    REMOTE_AREA_SURCHARGE: int = 3000

    REMOTE_AREAS = ["Jeju", "Ulleung"]

    def __init__(self, config: Optional[Dict[str, Union[int, str]]] = None):
        self.config = config or {}

    def calculateShippingFee(self, orderAmount: int, region: str) -> int:
        """Calculate the shipping fee for a given order."""
        if orderAmount >= self.FREE_SHIPPING_THRESHOLD:
            return 0
        fee = self.BASE_FEE
        for area in self.REMOTE_AREAS:
            if area in region:
                fee = fee + self.REMOTE_AREA_SURCHARGE
                break
        return fee
