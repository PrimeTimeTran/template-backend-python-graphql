from sqlalchemy import Column, String, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
import uuid

Base = declarative_base()


class Foo(Base):
    __tablename__ = "foos"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    done = Column(Boolean, default=False)
    title = Column(String, nullable=False)
    body = Column(Text, nullable=True)
