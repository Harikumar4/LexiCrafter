from graph.book_flow import build_book_graph
from dotenv import load_dotenv
from tqdm import tqdm
from utils.exporter import save_as_docx, save_as_pdf , save_as_audio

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

save_as_docx(title, final_state["proofread_text"])
save_as_pdf(title, final_state["proofread_text"])
save_as_audio(text, title)