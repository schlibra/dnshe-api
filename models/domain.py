from typing import Optional

from pydantic import BaseModel


class Domain(BaseModel):
    subdomain: Optional[str] = None
    rootdomain: Optional[str] = None
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "subdomain": "example",
                    "rootdomain": "cc.cd"
                }
            ]
        }
    }