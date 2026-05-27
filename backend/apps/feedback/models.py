from django.db import models


class Feedback(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    type = models.CharField(max_length=30, default='建议')
    title = models.CharField(max_length=200)
    content = models.TextField()
    reply = models.TextField(null=True, blank=True)
    status = models.IntegerField(default=0)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'feedback'
        managed = False
