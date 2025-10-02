# Intro

The foos are an example of how to work with our example project. Think of them like a todo/task.

We use resolvers to manage the typical CRUD dataflow actions for this resource.

1. Create

```graphql
mutation {
  createFoo(title: "New Foo", bdy: "Body text") {
    id
    title
    done
    bdy
  }
}
```

2. Read

```graphql
query {
  foos {
    id
    title
    done
    bdy
  }
}
```

4. Update

```graphql
mutation {
  updateFoo(id: "YOUR_UUID_HERE", title: "Updated Title", done: true) {
    id
    title
    done
    bdy
  }
}
```

6. Destroy

```graphql
mutation {
  deleteFoo(id: "YOUR_UUID_HERE")
}
```
