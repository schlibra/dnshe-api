from typing import Annotated, Optional
from fastapi import APIRouter, Header
from core.core import Core
from models import Response, APIModel

auth_router = APIRouter()

@auth_router.post('/', response_model=Response, tags=['Auth'])
async def auth_token(item: APIModel):
    return Core.auth_token(item)

@auth_router.get('/', response_model=Response, tags=['Auth'])
async def get_token(authorization: Annotated[Optional[str], Header()] = None):
    return Core.get_token(authorization)