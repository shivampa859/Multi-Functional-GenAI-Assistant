
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from core.llm import get_llm


def create_chain(
    system_prompt,
    human_prompt,
    temperature=0.3,
    max_output_tokens=4096
):
    llm = get_llm(
        temperature=temperature,
        max_output_tokens=max_output_tokens
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", human_prompt)
    ])

    chain = prompt | llm | StrOutputParser()

    return chain


def run_chain(chain, inputs):
    response = chain.invoke(inputs)

    return response
