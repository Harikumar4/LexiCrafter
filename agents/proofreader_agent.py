import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.3)

prompt = ChatPromptTemplate.from_template(
    "You are a professional editor. Proofread and improve the grammar, clarity, and flow of the following text:\n\n{chapter_text}"
)

chain = prompt | llm

def split_text(text , chunk_size = 2000 , chunk_overlap = 200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        separators=["\n\n", "\n", ".", " "]
    )
    return splitter.split_text(text)


def run_proofreader_agent(state):
    print("Proofreader agent working")

    chapter = state.get("chapter_text", "")
    chunks = split_text(chapter)

    improved_chunks = []
    for i, chunk in enumerate(chunks):
        print(f"Processing chunk {i+1}/{len(chunks)}")
        response = chain.invoke({"chapter_text": chunk})
        improved_chunks.append(response.content)

    state["proofread_text"] = "\n\n".join(improved_chunks)

    return state
