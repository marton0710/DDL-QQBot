from nonebot import require

require("nonebot_plugin_ddl_qqchan")
from httpx import URL, AsyncClient
from nonebot import on_command
from nonebot.adapters.qq import C2CMessageCreateEvent
from nonebot.plugin import PluginMetadata
from nonebot_plugin_ddl_qqchan.db import Target

from .config import Config, config

__plugin_meta__ = PluginMetadata(
    name="nonebot-plugin-ddl-fetch",
    description="用户主动获取作业的插件",
    usage="/list",
    config=Config,
)

list_cmd = on_command("list")
client = AsyncClient()


@list_cmd.handle()
async def _(event: C2CMessageCreateEvent):
    target = Target.get_targets_by_target_id(event.get_user_id())
    if target is None:
        await list_cmd.finish("找不到你的注册信息，请先注册")
    await client.post(
        URL(config.CQUPTDDL_URL).join("/api/qqpush/_/dying_homeworks"),
        params={"qqchan_id": target.id},
        headers={"X-API-Key": config.SEND_API_KEY},
    )
