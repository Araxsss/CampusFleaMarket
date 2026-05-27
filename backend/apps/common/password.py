import bcrypt


def hash_password(raw: str) -> str:
    if not raw:
        raise ValueError('密码不能为空')
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(raw.encode('utf-8'), salt).decode('utf-8')


def check_password(raw: str, hashed: str) -> bool:
    if not raw or not hashed:
        return False
    try:
        return bcrypt.checkpw(raw.encode('utf-8'), hashed.encode('utf-8'))
    except ValueError:
        return False
