import pytest
import httpx
import asyncio


@pytest.mark.asyncio
async def test_create_and_query_foo():
    url = "http://localhost:8080/graphql"
    mutation = """
    mutation {
      createFoo(title: "Test Foo", body: "Test Body") {
        id
        title
        body
        done
      }
    }
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json={"query": mutation})
        data = response.json()
        foo = data["data"]["createFoo"]
        assert foo["title"] == "Test Foo"
        assert foo["body"] == "Test Body"
        assert foo["done"] is False

    # Query foos
    query = """
    query {
      foos {
        id
        title
        body
        done
      }
    }
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json={"query": query})
        data = response.json()
        foos = data["data"]["foos"]
        assert any(f["title"] == "Test Foo" for f in foos)
