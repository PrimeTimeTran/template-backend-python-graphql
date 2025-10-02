import strawberry
import uuid
from typing import Optional
from src.graphql.foos.types import FooType
from src.graphql.foos.foo import Foo


@strawberry.type
class FooMutation:
    @strawberry.mutation
    async def create_foo(self, info, title: str, body: Optional[str] = None) -> FooType:
        db = info.context["db"]
        foo = Foo(id=uuid.uuid4(), done=False, title=title, body=body)
        db.add(foo)
        await db.commit()
        await db.refresh(foo)
        return FooType(id=foo.id, done=foo.done, title=foo.title, body=foo.body)

    @strawberry.mutation
    async def update_foo(
        self,
        info,
        id: uuid.UUID,
        title: Optional[str] = None,
        body: Optional[str] = None,
        done: Optional[bool] = None,
    ) -> Optional[FooType]:
        db = info.context["db"]
        foo = await db.get(Foo, id)
        if not foo:
            return None
        if title is not None:
            foo.title = title
        if body is not None:
            foo.body = body
        if done is not None:
            foo.done = done
        await db.commit()
        await db.refresh(foo)
        return FooType(id=foo.id, done=foo.done, title=foo.title, body=foo.body)

    @strawberry.mutation
    async def delete_foo(self, info, id: uuid.UUID) -> bool:
        db = info.context["db"]
        foo = await db.get(Foo, id)
        if not foo:
            return False
        await db.delete(foo)
        await db.commit()
        return True
