from django.db import models


class LoginLog(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=True, blank=True)
    username = models.CharField(max_length=50)
    ip = models.CharField(max_length=50, null=True, blank=True)
    ua = models.CharField(max_length=500, null=True, blank=True)
    login_time = models.DateTimeField(auto_now_add=True)
    result = models.CharField(max_length=20, default='成功')

    class Meta:
        db_table = 'login_log'
        managed = False
