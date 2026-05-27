from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import guard_admin
from .models import Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'sort', 'status', 'create_time']


@api_view(['GET'])
def list_categories(request):
    qs = Category.objects.all().order_by('sort', 'id')
    keyword = request.GET.get('keyword')
    if keyword:
        qs = qs.filter(name__icontains=keyword)
    page = request.GET.get('page')
    if page:
        records, total, p, s = paginate(qs, page, request.GET.get('size'))
        return Result.page(CategorySerializer(records, many=True).data, total, p, s)
    return Result.success(CategorySerializer(qs, many=True).data)


@api_view(['POST'])
def create_category(request):
    _, err = guard_admin(request)
    if err:
        return err
    data = request.data
    if not data.get('name'):
        return Result.error('分类名称必填')
    cat = Category.objects.create(
        name=data.get('name'),
        sort=int(data.get('sort') or 0),
        status=int(data.get('status') or 1),
    )
    return Result.success(CategorySerializer(cat).data, '新增成功')


@api_view(['PUT'])
def update_category(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    cat = Category.objects.filter(id=pk).first()
    if not cat:
        return Result.error('分类不存在')
    data = request.data
    for f in ('name', 'sort', 'status'):
        if f in data:
            setattr(cat, f, data.get(f))
    cat.save()
    return Result.success(CategorySerializer(cat).data, '修改成功')


@api_view(['DELETE'])
def delete_category(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    Category.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')
