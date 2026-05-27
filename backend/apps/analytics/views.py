import datetime
import re
from django.db.models import Count, Sum
from django.db.models.functions import TruncDate
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.authz import guard_admin, guard_plain_user
from apps.users.models import User
from apps.goods.models import Goods
from apps.orders.models import Order
from apps.categories.models import Category
from apps.loginlogs.models import LoginLog
from apps.comments.models import Comment
from apps.forum.models import ForumPost


@api_view(['GET'])
def overview(request):
    _, err = guard_admin(request)
    if err:
        return err
    user_total = User.objects.count()
    goods_total = Goods.objects.count()
    order_total = Order.objects.count()
    paid = Order.objects.exclude(status__in=('待付款', '已取消'))
    amount_total = paid.aggregate(s=Sum('amount'))['s'] or 0
    today_zero = datetime.datetime.combine(datetime.date.today(), datetime.time.min)
    week_ago = today_zero - datetime.timedelta(days=7)
    active_users = LoginLog.objects.filter(login_time__gte=week_ago, result='成功').values('username').distinct().count()
    return Result.success({
        'user_total': user_total,
        'goods_total': goods_total,
        'order_total': order_total,
        'amount_total': float(amount_total),
        'active_users': active_users,
    })


@api_view(['GET'])
def order_trend(request):
    _, err = guard_admin(request)
    if err:
        return err
    try:
        days = int(request.GET.get('days') or 30)
    except Exception:
        days = 30
    days = max(min(days, 90), 7)
    start = datetime.date.today() - datetime.timedelta(days=days - 1)
    qs = (Order.objects
          .filter(create_time__date__gte=start)
          .annotate(d=TruncDate('create_time'))
          .values('d')
          .annotate(cnt=Count('id'), amt=Sum('amount'))
          .order_by('d'))
    by_date = {r['d'].strftime('%Y-%m-%d'): r for r in qs if r['d']}
    dates, counts, amounts = [], [], []
    for i in range(days):
        d = (start + datetime.timedelta(days=i)).strftime('%Y-%m-%d')
        dates.append(d)
        row = by_date.get(d)
        counts.append(row['cnt'] if row else 0)
        amounts.append(float(row['amt'] or 0) if row else 0)
    return Result.success({'dates': dates, 'counts': counts, 'amounts': amounts})


@api_view(['GET'])
def category_rank(request):
    _, err = guard_admin(request)
    if err:
        return err
    rows = (Goods.objects.values('category_id')
            .annotate(cnt=Count('id'))
            .order_by('-cnt'))
    cat_names = {c.id: c.name for c in Category.objects.all()}
    data = [{'name': cat_names.get(r['category_id'], '其它'), 'value': r['cnt']} for r in rows]
    return Result.success(data)


@api_view(['GET'])
def goods_rank(request):
    _, err = guard_admin(request)
    if err:
        return err
    qs = Goods.objects.all().order_by('-view_count')[:10]
    data = [{'id': g.id, 'title': g.title, 'view_count': g.view_count,
             'favorite_count': g.favorite_count, 'price': float(g.price)} for g in qs]
    return Result.success(data)


@api_view(['GET'])
def user_active(request):
    _, err = guard_admin(request)
    if err:
        return err
    today = datetime.date.today()
    dates, counts = [], []
    for i in range(6, -1, -1):
        d = today - datetime.timedelta(days=i)
        cnt = LoginLog.objects.filter(login_time__date=d, result='成功').values('username').distinct().count()
        dates.append(d.strftime('%Y-%m-%d'))
        counts.append(cnt)
    return Result.success({'dates': dates, 'counts': counts})


@api_view(['GET'])
def order_status(request):
    _, err = guard_admin(request)
    if err:
        return err
    rows = Order.objects.values('status').annotate(cnt=Count('id'))
    return Result.success([{'name': r['status'], 'value': r['cnt']} for r in rows])


def _effective_orders():
    return Order.objects.exclude(status__in=('待付款', '已取消'))


@api_view(['GET'])
def seller_dashboard(request):
    u, err = guard_plain_user(request)
    if err:
        return err
    try:
        days = int(request.GET.get('days') or 30)
    except Exception:
        days = 30
    days = max(min(days, 90), 7)
    start = datetime.date.today() - datetime.timedelta(days=days - 1)

    seller_goods = Goods.objects.filter(seller_id=u.id)
    goods_ids = list(seller_goods.values_list('id', flat=True))
    orders = _effective_orders().filter(seller_id=u.id)
    amount_total = orders.aggregate(s=Sum('amount'))['s'] or 0
    comment_total = Comment.objects.filter(goods_id__in=goods_ids, status=1).count()

    trend_rows = (orders.filter(create_time__date__gte=start)
                  .annotate(d=TruncDate('create_time'))
                  .values('d')
                  .annotate(cnt=Count('id'), amount=Sum('amount'))
                  .order_by('d'))
    by_date = {r['d'].strftime('%Y-%m-%d'): r for r in trend_rows if r['d']}
    dates, counts, amounts = [], [], []
    for i in range(days):
        d = (start + datetime.timedelta(days=i)).strftime('%Y-%m-%d')
        row = by_date.get(d)
        dates.append(d)
        counts.append(row['cnt'] if row else 0)
        amounts.append(float(row['amount'] or 0) if row else 0)

    sales_rows = orders.values('goods_id').annotate(cnt=Count('id'), amount=Sum('amount')).order_by('-cnt', '-amount')[:10]
    goods_map = {g.id: g for g in Goods.objects.filter(id__in=[r['goods_id'] for r in sales_rows])}
    sales_rank = [{
        'goods_id': r['goods_id'],
        'title': goods_map.get(r['goods_id']).title if goods_map.get(r['goods_id']) else '',
        'sales_count': r['cnt'],
        'amount': float(r['amount'] or 0),
    } for r in sales_rows]

    interaction_rank = [{
        'id': g.id,
        'title': g.title,
        'view_count': g.view_count,
        'favorite_count': g.favorite_count,
        'stock': g.stock,
        'status': g.status,
    } for g in seller_goods.order_by('-view_count', '-favorite_count')[:10]]

    return Result.success({
        'cards': {
            'goods_count': seller_goods.count(),
            'order_count': orders.count(),
            'amount_total': float(amount_total),
            'comment_count': comment_total,
        },
        'trend': {'dates': dates, 'counts': counts, 'amounts': amounts},
        'sales_rank': sales_rank,
        'interaction_rank': interaction_rank,
    })


def _collect_words(text):
    stop_words = {'一个', '这个', '商品', '校园', '二手', '交易', '可以', '需要', '转让', '求购'}
    words = re.findall(r'[\u4e00-\u9fa5]{2,}|[A-Za-z0-9]{2,}', text or '')
    return [w for w in words if w not in stop_words]


@api_view(['GET'])
def goods_word_cloud(request):
    _, err = guard_admin(request)
    if err:
        return err
    counter = {}
    texts = list(Goods.objects.values_list('title', flat=True))
    texts += [c or '' for c in Comment.objects.filter(status=1).values_list('content', flat=True)]
    texts += list(ForumPost.objects.filter(status=1).values_list('title', flat=True))
    texts += list(ForumPost.objects.filter(status=1).values_list('content', flat=True))
    for text in texts:
        for word in _collect_words(text):
            counter[word] = counter.get(word, 0) + 1
    data = [{'name': k, 'value': v} for k, v in sorted(counter.items(), key=lambda item: item[1], reverse=True)[:80]]
    return Result.success(data)


@api_view(['GET'])
def forum_overview(request):
    _, err = guard_admin(request)
    if err:
        return err
    today = datetime.date.today()
    start = today - datetime.timedelta(days=29)
    rows = (ForumPost.objects.filter(create_time__date__gte=start)
            .annotate(d=TruncDate('create_time'))
            .values('d')
            .annotate(cnt=Count('id'))
            .order_by('d'))
    by_date = {r['d'].strftime('%Y-%m-%d'): r['cnt'] for r in rows if r['d']}
    dates, counts = [], []
    for i in range(30):
        d = (start + datetime.timedelta(days=i)).strftime('%Y-%m-%d')
        dates.append(d)
        counts.append(by_date.get(d, 0))
    type_rows = ForumPost.objects.values('post_type').annotate(cnt=Count('id')).order_by('-cnt')
    return Result.success({
        'post_total': ForumPost.objects.count(),
        'reply_total': ForumPost.objects.aggregate(s=Sum('reply_count'))['s'] or 0,
        'trend': {'dates': dates, 'counts': counts},
        'types': [{'name': r['post_type'], 'value': r['cnt']} for r in type_rows],
    })
