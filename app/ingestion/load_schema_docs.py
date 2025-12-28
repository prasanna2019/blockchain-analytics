def load_docs(client):
    client.batch.configure(batch_size=10)

    with client.batch as batch:
        batch.add_data_object(
            {
                "content": "ethereum.transactions.success indicates reverted tx",
                "table": "ethereum.transactions",
                "column": "success"
            },
            "SchemaDoc"
        )
