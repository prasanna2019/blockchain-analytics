import weaviate

def get_weaviate_client(url: str):
    return weaviate.Client(url)
