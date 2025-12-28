from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

def get_answer_chain():
    prompt = PromptTemplate(
        input_variables=["question", "data"],
        template="""
Answer the question using the data below.

Question:
{question}

Data:
{data}

Explain in simple terms.
"""
    )

    return LLMChain(
        llm=ChatOpenAI(temperature=0),
        prompt=prompt
    )
