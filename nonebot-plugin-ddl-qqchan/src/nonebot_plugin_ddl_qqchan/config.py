from nonebot import get_plugin_config
from pydantic import BaseModel


class Config(BaseModel):
    """Plugin Config Here"""

    DATABASE_URL: str  #  = 'sqlite:///./targets.db'
    RECV_API_KEY: str


# config = Config.model_validate(get_driver().config)
config = get_plugin_config(Config)
