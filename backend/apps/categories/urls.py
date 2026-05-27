from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_categories),
    path('create', views.create_category),
    path('update/<int:pk>', views.update_category),
    path('delete/<int:pk>', views.delete_category),
]
