import strawberry
from src.graphql.foos.queries import FooQuery
from src.graphql.foos.mutations import FooMutation

schema = strawberry.Schema(query=FooQuery, mutation=FooMutation)
