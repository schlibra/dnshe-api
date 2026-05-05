from typing import Annotated, Optional

from fastapi import APIRouter, Header
from core.utils import *
from models import *

auth_router = APIRouter()

@auth_router.post('/', response_model=Response, tags=['Auth'])
async def auth_token(item: APIModel):
    api_key = item.api_key
    api_secret = item.api_secret
    if api_key and api_secret:
        token = create_token({
            'api_key': item.api_key,
            'api_secret': item.api_secret
        })
        return {
            'code': 200,
            'message': 'Success',
            'data': {
                'token': token
            }
        }
    else:
        return {
            'code': 401,
            'message': 'No api_key or api_secret',
            'data': {}
        }

@auth_router.get('/', response_model=Response, tags=['Auth'])
async def get_token(authorization: Annotated[Optional[str], Header()] = None):
    if authorization:
        data = parse_token(authorization)
        return {
            'message': 'Success',
            'code': 200,
            'data': data
        }
    else:
        return {
            'message': 'No access token',
            'code': '401',
            'data': {}
        }