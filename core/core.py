import requests
from requests import JSONDecodeError

from core.config import config
from core.utils import make_header, create_token, parse_token
from models import Domain, Record, Keys, APIModel

endpoint = config.get('ENDPOINT')

class Core:
    @staticmethod
    def auth_token(item: APIModel):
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

    @staticmethod
    def get_token(token):
        if token:
            data = parse_token(token)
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

    @staticmethod
    def get_domains(token, page_size=200, page_num=1):
        res = requests.get(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'subdomains',
            'action': 'list',
            'page': page_num,
            'per_page': page_size
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def register_domains(token, domain_item: Domain):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'subdomains',
            'action': 'register'
        }, json={
            'subdomain': domain_item.subdomain,
            'rootdomain': domain_item.rootdomain
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def domain_detail(token, domain_id):
        res = requests.get(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'subdomains',
            'action': 'get',
            'subdomain_id': domain_id
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def delete_domain(token, domain_id):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'subdomains',
            'action': 'delete'
        }, json={
            'subdomain_id': domain_id
        }, headers=make_header(token))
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

    @staticmethod
    def renew_domain(token, domain_id):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'subdomains',
            'action': 'renew'
        }, json={
            'subdomain_id': domain_id
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def get_records(token, domain_id):
        res = requests.get(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'dns_records',
            'action': 'list',
            'subdomain_id': domain_id
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def create_record(token, domain_id, record_item: Record):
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
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def update_record(token, domain_id, record_id, record_item: Record):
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
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def delete_record(token, domain_id, record_id):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'dns_records',
            'action': 'delete'
        }, json={
            'record_id': record_id
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def get_keys(token):
        res = requests.get(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'keys',
            'action': 'list'
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def create_key(token, keys: Keys):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'keys',
            'action': 'create'
        }, json={
            'key_name': keys.key_name,
            'ip_whitelist': keys.ip_whitelist
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def delete_key(token, key_id):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'keys',
            'action': 'delete'
        }, json={
            'key_id': key_id
        }, headers=make_header(token))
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

    @staticmethod
    def regen_key(token, key_id):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'keys',
            'action': 'regenerate'
        }, json={
            'key_id': key_id
        }, headers=make_header(token))
        try:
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
        except JSONDecodeError as _e:
            return {
                'message': 'error',
                'code': 500,
                'data': {}
            }

    @staticmethod
    def get_quota(token):
        res = requests.post(endpoint, params={
            'm': 'domain_hub',
            'endpoint': 'quota'
        }, headers=make_header(token))
        try:
            data = res.json()
            if data.get('success'):
                return {
                    'message': 'success',
                    'code': 200,
                    'data': data.get('quota', {})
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