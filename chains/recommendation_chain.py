from langchain_core.prompts import PromptTemplate
from prompts.prompts import RECOMMEND_PROMPT
from utils.llm import get_llm

def recommend(text):

    prompt = PromptTemplate(
        template=RECOMMEND_PROMPT,
        input_variables=["text"]
    )

    chain = prompt | get_llm()

    result = chain.invoke({
        "text": text
    })

    return result.content