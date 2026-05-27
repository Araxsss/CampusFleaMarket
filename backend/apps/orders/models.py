from django.db import models


class Order(models.Model):
    id = models.AutoField(primary_key=True)
    order_no = models.CharField(max_length=50, unique=True)
    goods_id = models.IntegerField()
    buyer_id = models.IntegerField()
    seller_id = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='待付款')
    address = models.CharField(max_length=255, null=True, blank=True)
    remark = models.CharField(max_length=500, null=True, blank=True)
    pay_time = models.DateTimeField(null=True, blank=True)
    finish_time = models.DateTimeField(null=True, blank=True)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'orders'
        managed = False
