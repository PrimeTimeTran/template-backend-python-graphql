from fastapi import FastAPI

from strawberry.fastapi import GraphQLRouter
from src.graphql.schema import schema
from src.routes.system import router
from src.core.config import load_environment

load_environment()

app = FastAPI()


def get_context():
    from src.database.get_db import AsyncSessionLocal

    db = AsyncSessionLocal()
    return {"db": db}


gql_router = GraphQLRouter(schema, context_getter=get_context)
app.include_router(gql_router, prefix="/graphql")
app.include_router(router)


@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI + GraphQL project!"}
