from fastapi import FastAPI
from fastapi.requests import Request
from nonebot import get_app, get_bot, on_command
from nonebot.adapters.qq import Bot, C2CMessageCreateEvent
from nonebot.plugin import PluginMetadata

from nonebot_plugin_ddl_qqchan import service
from nonebot_plugin_ddl_qqchan.config import Config

__plugin_meta__ = PluginMetadata(
    name="qqchan",
    description="QQ酱官机版，一个运行在QQ官方机器人上的、类似于Server酱的消息推送服务",
    usage="""/register：为当前用户注册，会返回一个id
/list：列出当前用户的id
/revoke：注销当前用户的id
""",
    config=Config,
)
assert isinstance(app := get_app(), FastAPI), "不支持的驱动器"  # noqa: RUF018


register_cmd = on_command("register")


@register_cmd.handle()
async def _(e: C2CMessageCreateEvent):
    user_id = e.get_user_id()

    id = await service.handle_register_private(user_id)
    await register_cmd.finish(id)


revoke_cmd = on_command("revoke")


@revoke_cmd.handle()
async def _(e: C2CMessageCreateEvent):
    user_id = e.get_user_id()
    # 注销当前用户的所有id
    await service.handle_revoke_me(user_id)
    await revoke_cmd.finish("删除成功")


@app.get("/qqchan/send")
@app.post("/qqchan/send")
async def _(id: str, req: Request, msg: str | None = None):
    assert isinstance(bot := get_bot(), Bot), "不支持的adapter"  # noqa: RUF018
    if not msg:
        if not (body := await req.body()):
            return {"success": False, "msg": "请提供消息内容"}
        try:
            msg = body.decode("utf-8")
        except Exception:  # noqa: BLE001
            return {"success": False, "msg": "该消息无法被UTF-8解码"}
    try:
        await service.send_msg(bot, msg, id)
    except KeyError:
        return {"success": False, "msg": "无此id"}
    else:
        return {"success": True, "msg": "发送成功"}
