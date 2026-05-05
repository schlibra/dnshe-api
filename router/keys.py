from typing import Annotated, Optional
from fastapi import APIRouter, Header
from core.core import Core
from models import Keys, Response

keys_router = APIRouter()

@keys_router.get('/', response_model=Response, tags=['Keys'])
def get_keys(authorization: Annotated[Optional[str], Header()] = None):
    return Core.get_keys(authorization)

@keys_router.post('/', response_model=Response, tags=['Keys'])
def create_key(keys: Keys, authorization: Annotated[Optional[str], Header()] = None):
    return Core.create_key(authorization, keys)

@keys_router.delete('/{key_id}', response_model=Response, tags=['Keys'])
def delete_key(key_id: int, authorization: Annotated[Optional[str], Header()] = None):
    return Core.delete_key(authorization, key_id)

@keys_router.put('/{key_id}', response_model=Response, tags=['Keys'])
def regen_key(key_id: int, authorization: Annotated[Optional[str], Header()] = None):
    return Core.regen_key(authorization, key_id)
