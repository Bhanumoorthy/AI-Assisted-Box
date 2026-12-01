from decimal import Decimal
from itertools import permutations

from .models import ShippingBox


def product_fits(product, box):
    """Check whether one product can fit in a box in any 90-degree orientation."""
    product_dims = (product.length_cm, product.width_cm, product.height_cm)
    box_dims = (box.inner_length_cm, box.inner_width_cm, box.inner_height_cm)
    return any(
        all(product_dims[i] <= orientation[i] for i in range(3))
        for orientation in permutations(box_dims)
    )


def recommend_box(order):
    """
    Return the lowest-cost box passing the project's fit heuristic, or None.

    Heuristic: every individual product must fit in the box in some orientation;
    total item volume and total weight must not exceed box capacity. This is a
    practical first-pass heuristic, not a guaranteed 3-D packing solver.
    """
    items = list(order.items.select_related("product"))
    if not items:
        return None

    total_weight = sum(
        (item.product.weight_kg * item.quantity for item in items), Decimal("0")
    )
    total_volume = sum(
        (
            item.product.length_cm * item.product.width_cm *
            item.product.height_cm * item.quantity
            for item in items
        ),
        Decimal("0"),
    )

    candidates = []
    for box in ShippingBox.objects.all():
        box_volume = box.inner_length_cm * box.inner_width_cm * box.inner_height_cm
        if total_weight > box.max_weight_kg or total_volume > box_volume:
            continue
        if all(product_fits(item.product, box) for item in items):
            candidates.append(box)

    return min(
        candidates,
        key=lambda box: (
            box.cost,
            box.inner_length_cm * box.inner_width_cm * box.inner_height_cm,
        ),
        default=None,
    )
