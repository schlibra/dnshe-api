from typing import Optional

from pydantic import BaseModel


class Record(BaseModel):
    type: Optional[str] = None
    name: Optional[str] = None
    content: Optional[str] = None
    ttl: int = 600