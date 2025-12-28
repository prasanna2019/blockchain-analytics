from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain

def get_intent_chain():
    prompt = PromptTemplate(
        input_variables=["question"],
        template="""
Classify the user intent:
- analytics
- explanation
- schema

Question: {question}
Return only intent.
"""
    )

    return LLMChain(
        llm=ChatOpenAI(temperature=0),
        prompt=prompt
    )
