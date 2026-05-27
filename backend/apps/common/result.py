from rest_framework.response import Response


class Result:
    @staticmethod
    def success(data=None, msg='操作成功'):
        return Response({'code': 200, 'msg': msg, 'data': data})

    @staticmethod
    def error(msg='操作失败', code=500, data=None):
        return Response({'code': code, 'msg': msg, 'data': data})

    @staticmethod
    def page(records, total, page=1, size=10):
        return Response({
            'code': 200,
            'msg': '操作成功',
            'data': {
                'records': records,
                'total': total,
                'page': page,
                'size': size,
            },
        })
