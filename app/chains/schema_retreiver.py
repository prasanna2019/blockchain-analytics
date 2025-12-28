def retrieve_schema(client, query: str):
    result = client.query.get(
        "SchemaDoc",
        ["content", "table", "column"]
    ).with_near_text({
        "concepts": [query]
    }).with_limit(5).do()

    return [d["content"] for d in result["data"]["Get"]["SchemaDoc"]]
