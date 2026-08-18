import uuid

from nonebot.adapters.qq import Bot, MessageSegment

from nonebot_plugin_ddl_qqchan.db import Target


async def handle_register_private(user_id: str) -> str:
    existed_target = Target.get_targets_by_target_id(user_id)
    if existed_target is not None:
        return existed_target.id

    id = str(uuid.uuid4())
    Target(id=id, target_id=user_id, registrant=user_id).save()
    return id


async def handle_revoke_me(user_id: str):
    target = Target.get_targets_by_target_id(user_id)
    if target is None:
        return
    target.delete()


async def send_msg(bot: Bot, msg: str, id: str, ismarkdown: bool):
    target = Target.get_target_by_id(id)
    if ismarkdown:
        await bot.send_to_c2c(
            openid=target.target_id,
            message=MessageSegment.markdown(msg),
        )
    else:
        await bot.send_to_c2c(openid=target.target_id, message=msg)
