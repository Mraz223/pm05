from django.urls import path
from .views import catalog, tour_detail

app_name = 'tours'

urlpatterns = [
    path('catalog/', catalog, name='catalog'),
    path('tour/<int:pk>/', tour_detail, name='tour_detail'),
]
