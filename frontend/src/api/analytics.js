import request from '@/utils/request'

export const analyticsApi = {
  overview: () => request.get('/analytics/overview'),
  orderTrend: (days = 30) => request.get('/analytics/order-trend', { params: { days } }),
  categoryRank: () => request.get('/analytics/category-rank'),
  goodsRank: () => request.get('/analytics/goods-rank'),
  userActive: () => request.get('/analytics/user-active'),
  orderStatus: () => request.get('/analytics/order-status'),
  sellerDashboard: (days = 30) => request.get('/analytics/seller-dashboard', { params: { days } }),
  goodsWordCloud: () => request.get('/analytics/goods-word-cloud'),
  forumOverview: () => request.get('/analytics/forum-overview'),
}
