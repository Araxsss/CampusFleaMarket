from django.urls import path
from . import views

urlpatterns = [
    path('posts', views.posts),
    path('posts/<int:pk>', views.post_detail),
    path('posts/<int:pk>/replies', views.replies),
    path('admin/posts/<int:pk>/status', views.admin_post_status),
    path('admin/posts/<int:pk>/top', views.admin_post_top),
    path('admin/replies/<int:pk>/status', views.admin_reply_status),
]
