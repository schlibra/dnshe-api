from typing import Optional

from pydantic import BaseModel


class Keys(BaseModel):
    key_name: Optional[str] = None
    ip_whitelist: Optional[str] = None