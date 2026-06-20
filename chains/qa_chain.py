from langchain_core.prompts import PromptTemplate
from prompts.prompts import QA_PROMPT
from utils.llm import get_llm

def ask_question(text, question):

    prompt = PromptTemplate(
        template=QA_PROMPT,
        input_variables=["text", "question"]
    )

    chain = prompt | get_llm()

    result = chain.invoke({
        "text": text,
        "question": question
    })

    return result.content