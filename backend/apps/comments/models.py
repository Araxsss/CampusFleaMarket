from django.db import models


class Comment(models.Model):
    id = models.AutoField(primary_key=True)
    goods_id = models.IntegerField()
    order_id = models.IntegerField()
    user_id = models.IntegerField()
    rating = models.IntegerField(default=5)
    content = models.CharField(max_length=1000, null=True, blank=True)
    reply = models.CharField(max_length=1000, null=True, blank=True)
    status = models.IntegerField(default=1)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'comment'
        managed = False
