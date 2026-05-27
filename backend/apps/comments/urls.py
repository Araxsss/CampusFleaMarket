from django.urls import path
from . import views

urlpatterns = [
    path('list', views.list_comments),
    path('create', views.create_comment),
    path('reply/<int:pk>', views.reply_comment),
    path('toggle/<int:pk>', views.toggle_status),
    path('delete/<int:pk>', views.delete_comment),
]
