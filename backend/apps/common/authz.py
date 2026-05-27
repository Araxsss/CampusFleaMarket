"""接口权限：基于 JWT 解析后的 request.user（SimpleUser）。"""
from __future__ import annotations

from typing import Any, Optional, Tuple

from apps.common.result import Result


def auth_user(request) -> Optional[Any]:
    u = getattr(request, "user", None)
    if u is not None and getattr(u, "is_authenticated", False):
        return u
    return None


def guard_login(request) -> Tuple[Optional[Any], Optional[dict]]:
    u = auth_user(request)
    if not u:
        return None, Result.error("请先登录")
    return u, None


def guard_admin(request) -> Tuple[Optional[Any], Optional[dict]]:
    u, err = guard_login(request)
    if err:
        return None, err
    if getattr(u, "role", "") != "admin":
        return None, Result.error("无权限")
    return u, None


def guard_plain_user(request) -> Tuple[Optional[Any], Optional[dict]]:
    u, err = guard_login(request)
    if err:
        return None, err
    if getattr(u, "role", "") != "user":
        return None, Result.error("请使用前台用户账号")
    return u, None
