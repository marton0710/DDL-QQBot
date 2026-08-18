from nonebot import on_command
from nonebot.adapters.qq import Bot, MessageSegment
from nonebot.plugin import PluginMetadata

from . import docs

__plugin_meta__ = PluginMetadata(
    name="nonebot-plugin-ddl-help",
    description="聚合截止线机器人帮助模块",
    usage="/help",
)

command = on_command("help", aliases={"帮助"})


@command.handle()
async def _(bot: Bot):
    await command.finish(MessageSegment.markdown(docs.MAIN_HELP))
