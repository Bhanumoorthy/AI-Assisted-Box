from django.shortcuts import get_object_or_404, render
from .models import Order
from .services import recommend_box


def order_recommendation(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    box = recommend_box(order)
    return render(request, "boxes/recommendation.html", {"order": order, "box": box})
