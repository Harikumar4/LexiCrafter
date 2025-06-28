from graph.book_flow import build_book_graph
from dotenv import load_dotenv
from tqdm import tqdm
from utils.exporter import save_as_pdf , save_as_audio
from utils.formatter import format_book_docx

load_dotenv()

title=input("Enter your book title")

if not title:
    title = "Untitled Book"

initial_state = {
    "title": title,
    "outline": None,
    "chapter_text": None,
    "proofread_text": None,
    "user_confirmed": None
}

graph = build_book_graph()

print("\nRunning the book creation flow")
final_state = graph.invoke(initial_state)

title = final_state.get("title", "Untitled Book")
text = final_state.get("proofread_text", "")


title = final_state["title"]
chapters = final_state["chapter_text"].split("**Chapter ")[1:] 
chapters = [f"**Chapter {c.strip()}" for c in chapters]
format_book_docx(title, chapters)
# save_as_pdf(title, final_state["proofread_text"])
# save_as_audio(text, title)