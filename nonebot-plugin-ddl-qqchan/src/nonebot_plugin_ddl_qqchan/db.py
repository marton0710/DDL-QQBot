import time

from sqlmodel import Field, Session, SQLModel, create_engine, select

from nonebot_plugin_ddl_qqchan.config import config


class Target(SQLModel, table=True):
    id: str = Field(primary_key=True)
    target_id: str = Field(index=True, description="目标id，QQ的openid")
    created_at: int = Field(default_factory=lambda: int(time.time()))

    @classmethod
    def get_target_by_id(cls, id: str) -> Target:
        with get_session() as session:
            target = session.get(Target, id)
        if target is None:
            raise KeyError
        return target

    @classmethod
    def get_targets_by_target_id(cls, target_id: str) -> Target | None:
        sql = select(Target).where(Target.target_id == target_id)

        with get_session() as session:
            targets = session.exec(sql).one_or_none()
        return targets

    def save(self) -> Target:
        with get_session() as session:
            session.add(self)
            session.commit()
            session.refresh(self)
        return self

    def delete(self):
        with get_session() as session:
            session.delete(self)
            session.commit()


engine = create_engine(config.DATABASE_URL)
SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    return Session(engine)
