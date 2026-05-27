import os
import uuid
from django.conf import settings
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser

from apps.common.result import Result
from apps.common.authz import guard_login


@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload(request):
    _, err = guard_login(request)
    if err:
        return err
    f = request.FILES.get('file')
    if not f:
        return Result.error('未收到文件')
    ext = os.path.splitext(f.name)[1].lower()
    if ext not in ('.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp'):
        return Result.error('仅支持图片文件')
    new_name = uuid.uuid4().hex + ext
    path = settings.UPLOAD_DIR / new_name
    with open(path, 'wb') as w:
        for chunk in f.chunks():
            w.write(chunk)
    return Result.success('/upload/' + new_name, '上传成功')
