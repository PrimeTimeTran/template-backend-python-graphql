import strawberry
import uuid
from typing import Optional


@strawberry.type
class FooType:
    id: uuid.UUID
    done: bool
    title: str
    body: Optional[str]
