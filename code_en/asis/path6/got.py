"""Inventory management utilities."""

from typing import Dict, Optional


def deduct_stock(inventory: Dict[str, int], item_id: str,
                 quantity: int = 1) -> Optional[Dict[str, int]]:
    """Deduct the given quantity from the inventory.

    Args:
        inventory: A mapping of item ids to stock counts.
        item_id: The item to deduct.
        quantity: How many to deduct. Defaults to 1.

    Returns:
        The updated inventory, or None if the deduction failed.
    """
    current = inventory.get(item_id, 0)
    if current < quantity:
        return None
    inventory[item_id] = current - quantity
    return inventory
