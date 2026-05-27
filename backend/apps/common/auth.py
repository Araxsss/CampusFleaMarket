import jwt
from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed


class SimpleUser:
    """轻量级用户对象，配合 CustomJWTAuthentication 使用。"""

    def __init__(self, uid, username, role='user'):
        self.id = uid
        self.username = username
        self.role = role
        self.is_authenticated = True

    def __str__(self):
        return f'{self.username}({self.role})'


class CustomJWTAuthentication(BaseAuthentication):
    """从 Authorization 头解析 JWT，不依赖 Django 的 User 模型。"""

    def authenticate(self, request):
        auth = request.META.get('HTTP_AUTHORIZATION', '')
        if not auth:
            return None
        parts = auth.split()
        if len(parts) != 2 or parts[0].lower() not in ('bearer', 'token'):
            return None
        token = parts[1]
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('登录已过期，请重新登录')
        except jwt.InvalidTokenError:
            raise AuthenticationFailed('无效的登录凭证')
        user = SimpleUser(payload.get('uid'), payload.get('username'), payload.get('role', 'user'))
        return (user, token)


def make_token(uid, username, role='user'):
    import datetime
    exp = datetime.datetime.utcnow() + datetime.timedelta(days=7)
    payload = {'uid': uid, 'username': username, 'role': role, 'exp': exp}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')
