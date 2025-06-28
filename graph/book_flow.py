from langgraph.graph import StateGraph,END
from state import BookState

from agents.outline_agent import run_outline_agent
# from agents.proofreader_agent import run_proofreader_agent
from agents.writer_agent import run_writer_agent
from agents.review_node import await_user_review
# from agents.research_agent import run_research_ingestion_agent

def build_book_graph():
    builder = StateGraph(BookState)

    # builder.add_node("research_ingestion", run_research_ingestion_agent)
    builder.add_node("outline_agent",run_outline_agent)
    builder.add_node("review",await_user_review)
    builder.add_node("writer_agent",run_writer_agent)
    # builder.add_node("proofreader_agent",run_proofreader_agent)

    # builder.set_entry_point("research_ingestion")
    builder.set_entry_point("outline_agent")
    # builder.add_edge("research_ingestion", "outline_agent")
    builder.add_edge("outline_agent","review")

    builder.add_conditional_edges(
        "review",
        lambda state: state["user_confirmed"],
        {
            True: "writer_agent",
            False: "outline_agent"
        }
    )
    builder.add_edge("writer_agent",END)
    # builder.add_edge("writer_agent","proofreader_agent")
    # builder.add_edge("proofreader_agent",END)

    return builder.compile()