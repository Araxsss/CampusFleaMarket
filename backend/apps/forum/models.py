from django.db import models


class ForumPost(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    title = models.CharField(max_length=200)
    content = models.TextField()
    post_type = models.CharField(max_length=20, default='交流')
    view_count = models.IntegerField(default=0)
    reply_count = models.IntegerField(default=0)
    top = models.IntegerField(default=0)
    status = models.IntegerField(default=1)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'forum_post'
        managed = False


class ForumReply(models.Model):
    id = models.AutoField(primary_key=True)
    post_id = models.IntegerField()
    user_id = models.IntegerField()
    content = models.TextField()
    status = models.IntegerField(default=1)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'forum_reply'
        managed = False

