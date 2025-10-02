import strawberry
import uuid
from sqlalchemy import select
from typing import List, Optional
from src.graphql.foos.foo import Foo
from src.graphql.foos.types import FooType


@strawberry.type
class FooQuery:
    @strawberry.field
    async def foos(self, info) -> List[FooType]:
        db = info.context["db"]
        result = await db.execute(select(Foo))
        foos = result.scalars().all()
        return [FooType(id=f.id, done=f.done, title=f.title, body=f.body) for f in foos]

    @strawberry.field
    async def foo(self, id: uuid.UUID, info) -> Optional[FooType]:
        db = info.context["db"]
        result = await db.execute(select(Foo).filter(Foo.id == id))
        foo = result.scalars().first()
        if foo:
            return FooType(id=foo.id, done=foo.done, title=foo.title, body=foo.body)
        return None
