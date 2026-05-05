from typing import Annotated, Optional

from requests import JSONDecodeError

from core.config import config
import requests
from fastapi import APIRouter, Header

from models import Keys, Response

from core.utils import make_header

endpoint = config.get('ENDPOINT')
keys_router = APIRouter()

@keys_router.get('/', response_model=Response, tags=['Keys'])
def get_keys(authorization: Annotated[Optional[str], Header()] = None):
    res = requests.get(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'keys',
        'action': 'list'
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': 'Success',
            'code': 200,
            'data': {
                'keys': data.get('keys', []),
                'keys_count': data.get('count', 0)
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }

@keys_router.post('/', response_model=Response, tags=['Keys'])
def create_keys(keys: Keys, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'keys',
        'action': 'create'
    }, json={
        'key_name': keys.key_name,
        'ip_whitelist': keys.ip_whitelist
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': data.get('message'),
            'code': 200,
            'data': {
                'api_key': data.get('api_key'),
                'api_secret': data.get('api_secret')
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }

@keys_router.delete('/{key_id}', response_model=Response, tags=['Keys'])
def delete_keys(key_id: int, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'keys',
        'action': 'delete'
    }, json={
        'key_id': key_id
    }, headers=make_header(authorization))
    try:
        data = res.json()
        if data.get('success'):
            return {
                'message': data.get('message'),
                'code': 200,
                'data': {}
            }
        else:
            return {
                'message': data.get('message'),
                'code': 400,
                'data': {}
            }
    except JSONDecodeError as _e:
        return {
            'message': 'error',
            'code': 500,
            'data': {}
        }

@keys_router.put('/{key_id}', response_model=Response, tags=['Keys'])
def regen_keys(key_id: int, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'keys',
        'action': 'regenerate'
    }, json={
        'key_id': key_id
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': data.get('message'),
            'code': 200,
            'data': {
                'api_key': data.get('api_key'),
                'api_secret': data.get('api_secret')
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }
