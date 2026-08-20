from nonebot import get_plugin_config
from pydantic import BaseModel


class Config(BaseModel):
    DATABASE_URL: str
    CQUPTDDL_URL: str
    SEND_API_KEY: str


config = get_plugin_config(Config)
