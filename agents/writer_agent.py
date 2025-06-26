import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.7)

prompt_template = ChatPromptTemplate.from_template("""
You are an expert financial author.

Write a full book chapter based on the given chapter title below, with appropriate structure, clarity, and detail.

Make sure chapter content is not more than 100 words
                                                   

Chapter Title: {chapter_title}

Write the content now:
""")

chain = prompt_template | llm

def run_writer_agent(state):
    print("Writer agent working")

    title = state.get("title", "Untitled Book")
    outline = state.get("outline", "")

    chapter_titles = [line.strip(" *") for line in outline.splitlines() if line.strip().startswith("*")]
    all_chapters = []

    for title in chapter_titles:
        print(f"Writing: {title}")
        result = chain.invoke({"chapter_title": title})
        all_chapters.append(f"## {title}\n\n{result.content.strip()}")

    full_book = "\n\n".join(all_chapters)

    state["chapter_text"] = full_book
    return state
