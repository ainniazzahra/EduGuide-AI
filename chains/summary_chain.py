from langchain_core.prompts import PromptTemplate
from prompts.prompts import SUMMARY_PROMPT
from utils.llm import get_llm

def summarize(text):

    prompt = PromptTemplate(
        template=SUMMARY_PROMPT,
        input_variables=["text"]
    )

    chain = prompt | get_llm()

    result = chain.invoke({
        "text": text
    })

    return result.content