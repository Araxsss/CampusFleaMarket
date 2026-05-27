from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_banners),
    path('create', views.create_banner),
    path('update/<int:pk>', views.update_banner),
    path('delete/<int:pk>', views.delete_banner),
]
