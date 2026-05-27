from django.db import models


class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    sort = models.IntegerField(default=0)
    status = models.IntegerField(default=1)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'category'
        managed = False
