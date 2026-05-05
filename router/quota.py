from typing import Annotated, Optional
from fastapi import APIRouter, Header
from core.core import Core
from models import Response

quota_router = APIRouter()

@quota_router.get('/', response_model=Response, tags=['Quota'])
def get_quota(authorization: Annotated[Optional[str], Header()] = None):
    return Core.get_quota(authorization)