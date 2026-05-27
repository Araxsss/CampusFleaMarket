from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_notices),
    path('detail/<int:pk>', views.detail),
    path('create', views.create_notice),
    path('update/<int:pk>', views.update_notice),
    path('delete/<int:pk>', views.delete_notice),
]
