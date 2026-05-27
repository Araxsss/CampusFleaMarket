from django.db import models


class Goods(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    category_id = models.IntegerField()
    seller_id = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    stock = models.IntegerField(default=1)
    cover = models.CharField(max_length=255, null=True, blank=True)
    images = models.TextField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    condition = models.CharField(max_length=20, default='九成新')
    status = models.CharField(max_length=20, default='待审核')
    view_count = models.IntegerField(default=0)
    favorite_count = models.IntegerField(default=0)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'goods'
        managed = False
