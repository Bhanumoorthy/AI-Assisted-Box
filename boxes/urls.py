from django.urls import path
from . import views

urlpatterns = [
    path("orders/<int:order_id>/recommendation/", views.order_recommendation, name="order-recommendation"),
]
