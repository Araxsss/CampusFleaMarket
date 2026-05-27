from django.urls import path
from . import views

urlpatterns = [
    path('overview', views.overview),
    path('order-trend', views.order_trend),
    path('category-rank', views.category_rank),
    path('goods-rank', views.goods_rank),
    path('user-active', views.user_active),
    path('order-status', views.order_status),
    path('seller-dashboard', views.seller_dashboard),
    path('goods-word-cloud', views.goods_word_cloud),
    path('forum-overview', views.forum_overview),
]
