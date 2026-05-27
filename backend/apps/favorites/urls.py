from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_favorites),
    path('add', views.add_favorite),
    path('remove/<int:pk>', views.remove_favorite),
]
