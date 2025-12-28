from fastapi import FastAPI
from app.db.bigquery_client import get_bq_client
from app.vectorstore.weaviate_client import get_weaviate_client
from app.services.query_service import process_question
from app.core.config import WEAVIATE_URL

app = FastAPI()

bq_client = get_bq_client()
vector_client = get_weaviate_client(WEAVIATE_URL)

@app.post("/query")
def query(question: str):
    return process_question(
        question,
        bq_client,
        vector_client
    )
