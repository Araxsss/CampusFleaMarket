from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_orders),
    path('create', views.create_order),
    path('detail/<int:pk>', views.order_detail),
    path('pay/<int:pk>', views.pay),
    path('deliver/<int:pk>', views.deliver),
    path('confirm/<int:pk>', views.confirm),
    path('cancel/<int:pk>', views.cancel),
    path('delete/<int:pk>', views.delete_order),
]
