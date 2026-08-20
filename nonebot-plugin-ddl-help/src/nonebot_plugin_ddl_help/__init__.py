from nonebot import on_command, on_type
from nonebot.adapters.qq import FriendAddEvent, MessageSegment
from nonebot.plugin import PluginMetadata

from . import docs

__plugin_meta__ = PluginMetadata(
    name="nonebot-plugin-ddl-help",
    description="聚合截止线机器人帮助模块",
    usage="/help",
)

help_command = on_command("help", aliases={"帮助"})
friend_add = on_type(FriendAddEvent)


@help_command.handle()
@friend_add.handle()
async def _():
    await help_command.finish(MessageSegment.markdown(docs.MAIN_HELP))
