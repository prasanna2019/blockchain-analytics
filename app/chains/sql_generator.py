from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain

def get_sql_chain():
    prompt = PromptTemplate(
        input_variables=["question", "schema"],
        template="""
You are a senior data engineer.
Using ONLY the schema below, generate BigQuery SQL.

Schema:
{schema}

Question:
{question}

Rules:
- Read-only SQL
- Use partitions if available
- No DELETE/UPDATE
"""
    )

    return LLMChain(
        llm=ChatOpenAI(temperature=0),
        prompt=prompt
    )
