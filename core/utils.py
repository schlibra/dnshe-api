import sys
from datetime import datetime, timezone, timedelta
from typing import Any

import jwt

from .config import config


def create_token(data: dict):
    _data = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(hours=2)
    skey = config.get('JWT_SECRET_KEY')
    algo = config.get('JWT_ALGORITHM')
    _data.update({
        'exp': expire
    })
    token = jwt.encode(_data, skey, algorithm=algo)
    return token

def parse_token(token: str):
    if token.startswith('Bearer '):
        token = token[7:]
    skey = config.get('JWT_SECRET_KEY')
    algo = config.get('JWT_ALGORITHM')
    payload = jwt.decode(token, skey, algorithms=[algo])
    return payload

def make_header(token):
    payload = parse_token(token)
    return {
        'X-API-Key': payload.get('api_key', ''),
        'X-API-Secret': payload.get('api_secret', '')
    }

def args_get(index):
    if len(sys.argv) >= index + 1:
        return sys.argv[index]
    else:
        return None