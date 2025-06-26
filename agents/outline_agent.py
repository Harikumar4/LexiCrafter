import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.7)

prompt = ChatPromptTemplate.from_template(
    "You are a professional book planner. Generate a detailed and structured chapter outline for a non-fiction book titled: '{title}'." \
    "Keep maximum limit as 5 chapters for now and just  give chapter names and no need of subparts in each"
)


def run_outline_agent(state):
    print("Outline agent running")

    title = state.get("title","Untitled Book")
    chain = prompt | llm
    result = chain.invoke({"title":title})
    state["outline"] = result.content

    return state