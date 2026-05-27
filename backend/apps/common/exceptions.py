from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        detail = response.data.get('detail') if isinstance(response.data, dict) else str(response.data)
        return Response({'code': response.status_code, 'msg': detail or '请求异常', 'data': None})
    return Response({'code': 500, 'msg': str(exc), 'data': None})
