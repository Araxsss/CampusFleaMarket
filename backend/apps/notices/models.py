from django.db import models


class Notice(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    admin_id = models.IntegerField()
    top = models.IntegerField(default=0)
    status = models.IntegerField(default=1)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notice'
        managed = False
