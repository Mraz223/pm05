from django.urls import path
from .views import catalog, tour_detail, cart, add_to_cart, change_qty, confirm_order, qty_inc, qty_dec

app_name = 'tours'

urlpatterns = [
    path('catalog/', catalog, name='catalog'),
    path('tour/<int:pk>/', tour_detail, name='tour_detail'),
    path("cart/", cart, name="cart"),
    path("add/<int:pk>/", add_to_cart, name="add_to_cart"),
    path("qty/inc/<int:item_id>/", qty_inc, name="qty_inc"),
    path("qty/dec/<int:item_id>/", qty_dec, name="qty_dec"),
    path("confirm/", confirm_order, name="confirm_order"),
]
