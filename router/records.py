from typing import Annotated, Optional

import requests
from fastapi import APIRouter, Header
from models import *
from core.config import config
from core.utils import make_header

endpoint = config.get('ENDPOINT')

records_router = APIRouter()

@records_router.get('/{domain_id}/records', response_model=Response, tags=['Records'])
def get_records(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.get(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'dns_records',
        'action': 'list',
        'subdomain_id': domain_id
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': 'Success',
            'code': 200,
            'data': {
                'records': data.get('records', []),
                'records_count': data.get('count')
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }

@records_router.post('/{domain_id}/records', response_model=Response, tags=['Records'])
def create_records(domain_id: int, record_item: Record, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'dns_records',
        'action': 'create'
    }, json={
        'subdomain_id': domain_id,
        'type': record_item.type,
        'content': record_item.content,
        'name': record_item.name,
        'ttl': record_item.ttl
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': data.get('message'),
            'code': 200,
            'data': {
                'record_id': data.get('record_id'),
                'id': data.get('id')
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400
        }

@records_router.put('/{domain_id}/records/{record_id}', response_model=Response, tags=['Records'])
def update_record(domain_id: int, record_id: str, record_item: Record, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'dns_records',
        'action': 'update'
    }, json={
        'record_id': record_id,
        'type': record_item.type,
        'content': record_item.content,
        'name': record_item.name,
        'ttl': record_item.ttl
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': data.get('message'),
            'code': 200,
            'data': {
                'record_id': data.get('record_id'),
                'id': data.get('id'),
                'domain_id': domain_id
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }

@records_router.delete('/{domain_id}/records/{record_id}', response_model=Response, tags=['Records'])
def delete_record(domain_id: int, record_id: str, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'dns_records',
        'action': 'delete'
    }, json={
        'record_id': record_id
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': data.get('message'),
            'code': 200,
            'data': {
                'domain_id': domain_id
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }