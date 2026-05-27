from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_feedback),
    path('create', views.create_feedback),
    path('reply/<int:pk>', views.reply_feedback),
    path('delete/<int:pk>', views.delete_feedback),
]
