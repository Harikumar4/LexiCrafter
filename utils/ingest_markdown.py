import os
import re
from langchain.docstore.document import Document
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

def clean_markdown(text: str) -> str:
    text = re.sub(r'!\[.*?\]\(.*?\)', '', text)
    text = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'`[^`]+`', '', text)
    text = re.sub(r'\n{2,}', '\n\n', text)
    text = re.sub(r'[^a-zA-Z0-9\s.,;:!?\'\"()\[\]{}\-]', '', text)
    return text.strip()

def load_markdown_files(folder):
    docs = []
    for file in os.listdir(folder):
        if file.endswith(".md"):
            path = os.path.join(folder, file)
            with open(path, "r", encoding="utf-8") as f:
                raw_text = f.read()
                cleaned_text = clean_markdown(raw_text)
                docs.append(Document(page_content=cleaned_text, metadata={"source": file}))
    return docs

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

if __name__ == "__main__":
    markdown_folder = "output"
    chroma_dir = "chroma_db"
    documents = load_markdown_files(markdown_folder)
    vectorstore = Chroma.from_documents(documents, embedding=embedding_model, persist_directory=chroma_dir)
    vectorstore.persist()
    print(f"Vector embeddings stored in chroma db")
