from typing import Annotated, Optional
import requests
from fastapi import APIRouter, Header
from core.config import config
from core.utils import make_header
from models import Response

endpoint = config.get('ENDPOINT')

quota_router = APIRouter()

@quota_router.get('/', response_model=Response, tags=['Quota'])
def get_quota(authorization: Annotated[Optional[str], Header()] = None):
    res = requests.post(endpoint, params={
        'm': 'domain_hub',
        'endpoint': 'quota'
    }, headers=make_header(authorization))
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