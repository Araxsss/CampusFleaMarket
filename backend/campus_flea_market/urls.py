from django.urls import path, include, re_path
from django.views.static import serve
from django.conf import settings

urlpatterns = [
    path('api/user/', include('apps.users.urls')),
    path('api/category/', include('apps.categories.urls')),
    path('api/goods/', include('apps.goods.urls')),
    path('api/orders/', include('apps.orders.urls')),
    path('api/comment/', include('apps.comments.urls')),
    path('api/favorite/', include('apps.favorites.urls')),
    path('api/feedback/', include('apps.feedback.urls')),
    path('api/notice/', include('apps.notices.urls')),
    path('api/loginlog/', include('apps.loginlogs.urls')),
    path('api/banner/', include('apps.banners.urls')),
    path('api/file/', include('apps.files.urls')),
    path('api/analytics/', include('apps.analytics.urls')),
    path('api/chat/', include('apps.chat.urls')),
    path('api/forum/', include('apps.forum.urls')),
    re_path(r'^upload/(?P<path>.*)$', serve, {'document_root': str(settings.UPLOAD_DIR)}),
]
