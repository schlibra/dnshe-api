from typing import Annotated, Optional

import requests
from fastapi import APIRouter, Header

from core.utils import *
from models import *

endpoint = config.get('ENDPOINT')

domains_router = APIRouter()

@domains_router.get('/', response_model=Response, tags=['Domains'])
def get_domains(authorization: Annotated[Optional[str], Header()] = None, page_size=200, page_num=1):
    res = requests.get(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'subdomains',
        'action': 'list',
        'page': page_num,
        'per_page': page_size
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'code': 200,
            'message': 'Success',
            'data': {
                'items': data.get('subdomains', []),
                'page_num': data.get('pagination', {}).get('page', 1),
                'page_size': data.get('pagination', {}).get('per_page', 200),
                'next_page': data.get('pagination', {}).get('next_page')
            }
        }
    else:
        return {
            'code': 400,
            'message': data.get('message'),
            'data': {}
        }

@domains_router.post('/', response_model=Response, tags=['Domains'])
def register_domains(domain_item: Domain, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'subdomains',
        'action': 'register'
    }, json={
        'subdomain': domain_item.subdomain,
        'rootdomain': domain_item.rootdomain
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': 'Success',
            'code': 200,
            'data': {
                'domain_id': data.get('subdomain_id'),
                'domain': data.get('full_domain')
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }

@domains_router.get('/{domain_id}', response_model=Response, tags=['Domains'])
def domain_detail(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.get(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'subdomains',
        'action': 'get',
        'subdomain_id': domain_id
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': 'Success',
            'code': 200,
            'data': {
                'info': data.get('subdomain', {}),
                'records': data.get('dns_records', []),
                'record_count': data.get('dns_count', 0)
            }
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }

@domains_router.delete('/{domain_id}', response_model=Response, tags=['Domains'])
def delete_domain(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'subdomains',
        'action': 'delete'
    }, json={
        'subdomain_id': domain_id
    }, headers=make_header(authorization))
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

@domains_router.put('/{domain_id}', response_model=Response, tags=['Domains'])
def renew_domain(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'subdomains',
        'action': 'renew'
    }, json={
        'subdomain_id': domain_id
    }, headers=make_header(authorization))
    data = res.json()
    if data.get('success'):
        return {
            'message': data.get('message'),
            'code': 200,
            'data': data
        }
    else:
        return {
            'message': data.get('message'),
            'code': 400,
            'data': {}
        }
