from typing import Annotated

from fastapi import Depends, FastAPI, Query
from fastapi.requests import Request
from nonebot import get_app, get_bot, on_command, on_type
from nonebot.adapters.qq import Bot, C2CMessageCreateEvent, FriendDelEvent
from nonebot.plugin import PluginMetadata

from nonebot_plugin_ddl_qqchan import service
from nonebot_plugin_ddl_qqchan.apikey import verify_api_key
from nonebot_plugin_ddl_qqchan.config import Config

__plugin_meta__ = PluginMetadata(
    name="qqchan",
    description="给CQUPTDDL项目适配的qqchan",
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
friend_del = on_type(FriendDelEvent)


@revoke_cmd.handle()
@friend_del.handle()
async def _(e: C2CMessageCreateEvent | FriendDelEvent):
    user_id = e.get_user_id()
    # 注销当前用户的所有id
    await service.handle_revoke_me(user_id)
    if isinstance(e, C2CMessageCreateEvent):
        await revoke_cmd.finish("删除成功")


@app.post("/qqchan/send")
async def _(
    id: Annotated[str, Query()],
    req: Request,
    bot: Annotated[Bot, Depends(get_bot)],
    _: Annotated[None, Depends(verify_api_key)],
    ismarkdown: Annotated[bool, Query()] = False,
):
    if not (body := await req.body()):
        return {"success": False, "msg": "请提供消息内容"}
    try:
        msg = body.decode("utf-8")
    except Exception:  # noqa: BLE001
        return {"success": False, "msg": "该消息无法被UTF-8解码"}
    try:
        await service.send_msg(bot, msg, id, ismarkdown)
    except KeyError:
        return {"success": False, "msg": "无此id"}
    else:
        return {"success": True, "msg": "发送成功"}
