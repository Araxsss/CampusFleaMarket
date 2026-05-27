from django.db import models


class ChatConversation(models.Model):
    id = models.AutoField(primary_key=True)
    goods_id = models.IntegerField()
    buyer_id = models.IntegerField()
    seller_id = models.IntegerField()
    last_message = models.CharField(max_length=500, null=True, blank=True)
    last_time = models.DateTimeField(null=True, blank=True)
    buyer_unread = models.IntegerField(default=0)
    seller_unread = models.IntegerField(default=0)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'chat_conversation'
        managed = False


class ChatMessage(models.Model):
    id = models.AutoField(primary_key=True)
    conversation_id = models.IntegerField()
    sender_id = models.IntegerField()
    receiver_id = models.IntegerField()
    content = models.CharField(max_length=1000)
    read_flag = models.IntegerField(default=0)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'chat_message'
        managed = False

