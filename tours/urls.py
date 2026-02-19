from django.urls import path
from . import views

app_name = "tours"

urlpatterns = [
    path("catalog/", views.catalog, name="catalog"),
    path("tour/<int:pk>/", views.tour_detail, name="tour_detail"),

    path("cart/", views.cart, name="cart"),
    path("add/<int:pk>/", views.add_to_cart, name="add_to_cart"),
    path("qty/inc/<int:item_id>/", views.qty_inc, name="qty_inc"),
    path("qty/dec/<int:item_id>/", views.qty_dec, name="qty_dec"),
    path("confirm/", views.confirm_order, name="confirm_order"),

    path("profile/", views.profile, name="profile"),
    path("order/delete/<int:order_id>/", views.delete_order, name="delete_order"),
]