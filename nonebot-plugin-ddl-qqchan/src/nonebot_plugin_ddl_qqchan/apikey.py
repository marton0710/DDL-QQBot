from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

from nonebot_plugin_ddl_qqchan.config import config

need_api_key = APIKeyHeader(name="X-API-Key")


def verify_api_key(api_key: Annotated[str, Depends(need_api_key)]):
    if api_key != config.RECV_API_KEY:
        raise HTTPException(401)
