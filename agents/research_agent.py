import asyncio
from utils.crawling import get_top_crawlable_sites, crawl_and_save_batch
from utils.ingest_markdown import load_markdown_files, clean_markdown
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def run_research_ingestion_agent(state):
    query = state["title"]
    print(f"\n[Research Agent] Running web crawl + ingestion for: {query}")
    
    crawlable_sites = get_top_crawlable_sites(query, needed=10)
    if not crawlable_sites:
        print("No crawlable URLs found.")
        return state  
    
    asyncio.run(crawl_and_save_batch(crawlable_sites, batch_size=5))

    documents = load_markdown_files("output")
    print(f"Loaded {len(documents)} cleaned documents for ingestion.")

    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(documents, embedding=embedding_model, persist_directory="chroma_db")
    vectorstore.persist()
    print("[Research Agent] Chroma DB updated.")

    return state