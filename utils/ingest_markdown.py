import os
import re

from langchain_core.documents import Document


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


def load_markdown_files(folder: str) -> list[Document]:
    docs = []
    for file in os.listdir(folder):
        if file.endswith(".md"):
            path = os.path.join(folder, file)
            with open(path, "r", encoding="utf-8") as f:
                cleaned_text = clean_markdown(f.read())
            if cleaned_text:
                docs.append(Document(page_content=cleaned_text, metadata={"source": file}))
    return docs
