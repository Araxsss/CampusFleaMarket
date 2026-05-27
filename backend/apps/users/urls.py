from django.urls import path
from . import views

urlpatterns = [
    path('register', views.register),
    path('login', views.login),
    path('forgot', views.forgot),
    path('info', views.info),
    path('update', views.update),
    path('password', views.change_password),
    path('list', views.user_list),
    path('detail/<int:pk>', views.admin_user_detail),
    path('admin-update/<int:pk>', views.admin_update_user),
    path('toggle/<int:pk>', views.toggle_status),
    path('delete/<int:pk>', views.delete_user),
    path('admin/list', views.admin_list),
    path('admin/create', views.admin_create),
    path('admin/update/<int:pk>', views.admin_update),
    path('admin/delete/<int:pk>', views.admin_delete),
]
