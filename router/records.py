from typing import Annotated, Optional
from fastapi import APIRouter, Header
from core.core import Core
from models import Response, Record
from core.config import config

endpoint = config.get('ENDPOINT')

records_router = APIRouter()

@records_router.get('/{domain_id}/records', response_model=Response, tags=['Records'])
def get_records(domain_id: int, authorization: Annotated[Optional[str], Header()] = None):
    return Core.get_records(authorization, domain_id)

@records_router.post('/{domain_id}/records', response_model=Response, tags=['Records'])
def create_record(domain_id: int, record_item: Record, authorization: Annotated[Optional[str], Header()] = None):
    return Core.create_record(authorization, domain_id, record_item)

@records_router.put('/{domain_id}/records/{record_id}', response_model=Response, tags=['Records'])
def update_record(domain_id: int, record_id: str, record_item: Record, authorization: Annotated[Optional[str], Header()] = None):
    return Core.update_record(authorization, domain_id, record_id, record_item)

@records_router.delete('/{domain_id}/records/{record_id}', response_model=Response, tags=['Records'])
def delete_record(domain_id: int, record_id: str, authorization: Annotated[Optional[str], Header()] = None):
    return Core.delete_record(authorization, domain_id, record_id)