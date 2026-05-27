import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    component: () => import('@/layouts/FrontLayout.vue'),
    children: [
      { path: '', name: 'home', component: () => import('@/views/front/Home.vue') },
      { path: 'goods', name: 'goodsList', component: () => import('@/views/front/GoodsList.vue') },
      { path: 'goods/:id', name: 'goodsDetail', component: () => import('@/views/front/GoodsDetail.vue') },
      { path: 'forum', name: 'forumList', component: () => import('@/views/front/ForumList.vue') },
      { path: 'forum/:id', name: 'forumDetail', component: () => import('@/views/front/ForumDetail.vue') },
      { path: 'notice', name: 'noticeList', component: () => import('@/views/front/NoticeList.vue') },
      { path: 'notice/:id', name: 'noticeDetail', component: () => import('@/views/front/NoticeDetail.vue') },
      {
        path: 'user',
        component: () => import('@/views/front/UserCenter.vue'),
        children: [
          { path: '', redirect: '/user/profile' },
          { path: 'profile', component: () => import('@/views/front/user/Profile.vue') },
          { path: 'my-goods', component: () => import('@/views/front/user/MyGoods.vue') },
          { path: 'my-orders', component: () => import('@/views/front/user/MyOrders.vue') },
          { path: 'my-favorites', component: () => import('@/views/front/user/MyFavorites.vue') },
          { path: 'my-comments', component: () => import('@/views/front/user/MyComments.vue') },
          { path: 'my-posts', component: () => import('@/views/front/user/MyPosts.vue') },
          { path: 'seller-dashboard', component: () => import('@/views/front/user/SellerDashboard.vue') },
          { path: 'chat', component: () => import('@/views/front/user/ChatCenter.vue') },
          { path: 'feedback', component: () => import('@/views/front/user/Feedback.vue') },
          { path: 'password', component: () => import('@/views/front/user/ChangePassword.vue') },
          { path: 'publish', component: () => import('@/views/front/user/PublishGoods.vue') },
        ],
      },
    ],
  },
  { path: '/login', component: () => import('@/views/front/Login.vue') },
  { path: '/register', component: () => import('@/views/front/Register.vue') },
  { path: '/forgot', component: () => import('@/views/front/Forgot.vue') },
  { path: '/admin/login', component: () => import('@/views/admin/AdminLogin.vue') },
  {
    path: '/admin',
    component: () => import('@/layouts/AdminLayout.vue'),
    redirect: '/admin/dashboard',
    children: [
      { path: 'dashboard', component: () => import('@/views/admin/Dashboard.vue') },
      { path: 'goods', component: () => import('@/views/admin/GoodsManage.vue') },
      { path: 'goods/audit', component: () => import('@/views/admin/GoodsAudit.vue') },
      { path: 'category', component: () => import('@/views/admin/CategoryManage.vue') },
      { path: 'user', component: () => import('@/views/admin/UserManage.vue') },
      { path: 'admin-user', component: () => import('@/views/admin/AdminUserManage.vue') },
      { path: 'order', component: () => import('@/views/admin/OrderManage.vue') },
      { path: 'comment', component: () => import('@/views/admin/CommentManage.vue') },
      { path: 'feedback', component: () => import('@/views/admin/FeedbackManage.vue') },
      { path: 'notice', component: () => import('@/views/admin/NoticeManage.vue') },
      { path: 'banner', component: () => import('@/views/admin/BannerManage.vue') },
      { path: 'forum', component: () => import('@/views/admin/ForumManage.vue') },
      { path: 'loginlog', component: () => import('@/views/admin/LoginLogManage.vue') },
      { path: 'statistics', component: () => import('@/views/admin/Statistics.vue') },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const role = localStorage.getItem('role')
  if (to.path.startsWith('/admin') && to.path !== '/admin/login') {
    if (!token || role !== 'admin') return next('/admin/login')
  }
  if (to.path.startsWith('/user') && !token) return next('/login')
  next()
})

export default router
