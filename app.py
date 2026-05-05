import argparse

import uvicorn
from fastapi import FastAPI, APIRouter

from router import auth_router, domains_router, records_router, keys_router, quota_router

parser = argparse.ArgumentParser()
parser.add_argument('--host', type=str, default='localhost')
parser.add_argument('--port', type=int, default=10580)
args = parser.parse_args()
app = FastAPI(title="DNSHE API")
api_router = APIRouter(prefix='/api')
api_router.include_router(auth_router, prefix='/auth')
api_router.include_router(domains_router, prefix='/domains')
api_router.include_router(records_router, prefix='/domains')
api_router.include_router(keys_router, prefix='/keys')
api_router.include_router(quota_router, prefix='/quota')
app.include_router(api_router)

if __name__ == '__main__':
    uvicorn.run(app, host=args.host, port=args.port)
