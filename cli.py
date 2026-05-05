from pprint import pprint
from dotenv import load_dotenv
from core.core import Core
from core.utils import args_get
import os
from models import APIModel, Domain, Keys, Record

if __name__ == '__main__':
    load_dotenv()
    token = os.getenv("DNSHE-API-TOKEN")
    name = args_get(1)
    if name == 'auth':
        if api_key := args_get(2):
            if api_secret := args_get(3):
                api_model = APIModel(api_key=api_key, api_secret=api_secret)
                data = Core.auth_token(api_model)
                pprint(data)
                with open('.env', 'w', encoding='utf8') as f:
                    token = data.get('data', {}).get('token', '')
                    f.write(f'DNSHE-API-TOKEN={token}')
        else:
            pprint(Core.get_token(token))
    elif name == 'domains':
        action = args_get(2)
        if action == 'get':
            pprint(Core.get_domains(token))
        elif action == 'register':
            subdomain = args_get(3)
            rootdomain = args_get(4)
            domain = Domain(subdomain=subdomain, rootdomain=rootdomain)
            pprint(Core.register_domains(token, domain))
        elif action == 'detail':
            domain_id = args_get(3)
            pprint(Core.domain_detail(token, domain_id))
        elif action == 'delete':
            domain_id = args_get(3)
            pprint(Core.delete_domain(token, domain_id))
        elif action == 'renew':
            domain_id = args_get(3)
            pprint(Core.renew_domain(token, domain_id))
        else:
            print("action argument error")
    elif name == 'keys':
        action = args_get(2)
        if action == 'get':
            pprint(Core.get_keys(token))
        elif action == 'create':
            key_name = args_get(3)
            whitelist = args_get(4)
            keys = Keys(key_name=key_name, ip_whitelist=whitelist)
            pprint(Core.create_key(token, keys))
        elif action == 'delete':
            key_id = args_get(3)
            pprint(Core.delete_key(token, key_id))
        elif action == 'regen':
            key_id = args_get(3)
            pprint(Core.regen_key(token, key_id))
        else:
            print("action argument error")
    elif name == 'quota':
        pprint(Core.get_quota(token))
    elif name == 'records':
        action = args_get(2)
        if action == 'get':
            domain_id = args_get(3)
            pprint(Core.get_records(token, domain_id))
        elif action == 'create':
            domain_id = args_get(3)
            _type = args_get(4)
            name = args_get(5)
            content = args_get(6)
            ttl = args_get(7)
            record = Record(type=_type, name=name, content=content, ttl=ttl)
            pprint(Core.create_record(token, domain_id, record))
        elif action == 'update':
            domain_id = args_get(3)
            record_id = args_get(4)
            _type = args_get(5)
            name = args_get(6)
            content = args_get(7)
            ttl = args_get(8)
            record = Record(type=_type, name=name, content=content, ttl=ttl)
            pprint(Core.update_record(token, domain_id, record_id, record))
        elif action == 'delete':
            domain_id = args_get(3)
            record_id = args_get(4)
            pprint(Core.delete_record(token, domain_id, record_id))
        else:
            print("action argument error")
    else:
        print("first argument error")
