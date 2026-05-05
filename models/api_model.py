from typing import Optional

from pydantic import BaseModel


class APIModel(BaseModel):
    api_key: Optional[str] = None
    api_secret: Optional[str] = None
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "api_key": "XXX",
                    "api_secret": "XXX"
                }
            ]
        }
    }
