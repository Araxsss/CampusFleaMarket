from rest_framework import serializers
from .models import User, AdminUser


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'real_name', 'phone', 'email', 'avatar',
                  'gender', 'campus', 'role', 'status', 'create_time']


class AdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdminUser
        fields = ['id', 'username', 'real_name', 'avatar', 'last_login_time', 'create_time']
