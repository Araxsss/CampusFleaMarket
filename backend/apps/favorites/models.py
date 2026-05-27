from django.db import models


class Favorite(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    goods_id = models.IntegerField()
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'favorite'
        managed = False
        unique_together = (('user_id', 'goods_id'),)
