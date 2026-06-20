from langchain_core.prompts import PromptTemplate
from prompts.prompts import QUIZ_PROMPT
from utils.llm import get_llm

def generate_quiz(text):

    prompt = PromptTemplate(
        template=QUIZ_PROMPT,
        input_variables=["text"]
    )

    chain = prompt | get_llm()

    result = chain.invoke({
        "text": text
    })

    return result.content