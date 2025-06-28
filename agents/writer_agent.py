import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.7)

prompt_template = ChatPromptTemplate.from_template("""
You are an expert financial author.

Write a full book chapter based on the given chapter title. Use the following formatting rules:

- Start with a short introduction paragraph.
- Use ***Subheading*** to organize the content into sections.
- Use - **Key Term:** explanation for bullet points.
- Use 1., 2., 3. for numbered steps when needed.
- Do not repeat the chapter title in the content.
- Do not add any comments, explanations, or notes — only the chapter content.
- Keep total content under 100 words.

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
        formatted_chapter = f"**Chapter {chapter_titles.index(title)+1}: {title}**\n\n{result.content.strip()}"
        all_chapters.append(formatted_chapter)

    full_book = "\n\n".join(all_chapters)

    state["chapter_text"] = full_book
    return state
