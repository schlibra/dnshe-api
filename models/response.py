from typing import Any

from pydantic import BaseModel


class Response(BaseModel):
    message: str
    code: int
    data: dict[Any, Any] = None
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "message": "Success",
                    "code": 200,
                    "data": {}
                }
            ]
        }
    }