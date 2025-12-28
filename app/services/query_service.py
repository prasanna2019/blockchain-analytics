from app.chains.intent_classifier import get_intent_chain
from app.chains.sql_generator import get_sql_chain
from app.chains.sql_validator import validate_sql
from app.chains.answer_generator import get_answer_chain
from app.db.query_executor import run_query

def process_question(question, bq_client, vector_client):
    intent = get_intent_chain().run(question)

    schema = "ethereum.transactions(hash, success, block_date)"
    sql = get_sql_chain().run(
        question=question,
        schema=schema
    )

    validate_sql(sql)

    df = run_query(bq_client, sql)
    answer = get_answer_chain().run(
        question=question,
        data=df.head(20).to_string()
    )

    return {
        "answer": answer,
        "sql": sql,
        "rows": len(df)
    }
