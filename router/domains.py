from typing import Annotated, Optional
from fastapi import APIRouter, Header
from core.core import Core
from models import Response, Domain

domains_router = APIRouter()

@domains_router.get('/', response_model=Response, tags=['Domains'])
def get_domains(authorization: Annotated[Optional[str], Header()] = None, page_size=200, page_num=1):
    return Core.get_domains(authorization, page_size, page_num)

@domains_router.post('/', response_model=Response, tags=['Domains'])
def register_domains(domain_item: Domain, authorization: Annotated[Optional[str], Header()] = None):
    return Core.register_domains(authorization, domain_item)

@domains_router.get('/{domain_id}', response_model=Response, tags=['Domains'])
def domain_detail(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    return Core.domain_detail(authorization, domain_id)

@domains_router.delete('/{domain_id}', response_model=Response, tags=['Domains'])
def delete_domain(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    return Core.delete_domain(authorization, domain_id)

@domains_router.put('/{domain_id}', response_model=Response, tags=['Domains'])
def renew_domain(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    return Core.renew_domain(authorization, domain_id)
