from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_goods),
    path('hot', views.hot_goods),
    path('latest', views.latest_goods),
    path('detail/<int:pk>', views.detail),
    path('create', views.create_goods),
    path('update/<int:pk>', views.update_goods),
    path('delete/<int:pk>', views.delete_goods),
    path('audit/<int:pk>', views.audit_goods),
    path('status/<int:pk>', views.change_status),
]
