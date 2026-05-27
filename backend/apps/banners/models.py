from django.db import models


class Banner(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100, null=True, blank=True)
    image = models.CharField(max_length=255)
    link = models.CharField(max_length=255, null=True, blank=True)
    position = models.CharField(max_length=30, default='home')
    sort = models.IntegerField(default=0)
    status = models.IntegerField(default=1)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'banner'
        managed = False
