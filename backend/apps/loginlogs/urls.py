from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_logs),
    path('delete/<int:pk>', views.delete_log),
    path('clear', views.clear_logs),
]
