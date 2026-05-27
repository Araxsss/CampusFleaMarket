def paginate(queryset, page: int = 1, size: int = 10):
    try:
        page = max(int(page or 1), 1)
    except Exception:
        page = 1
    try:
        size = max(int(size or 10), 1)
    except Exception:
        size = 10
    total = queryset.count()
    records = list(queryset[(page - 1) * size: page * size])
    return records, total, page, size
