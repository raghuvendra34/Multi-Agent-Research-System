"""LangGraph version of the research pipeline.

`pipeline.py` runs the four stages in a fixed sequence — Search -> Reader ->
Writer -> Critic — and the Critic's feedback is printed, then discarded.
This module expresses the same stages as a real LangGraph StateGraph with
shared state, and closes the review loop:

    START -> search -> reader -> writer -> critic --+-> END   (rating >= PASS_SCORE)
                                                      |
                                                      +-> writer (revise with feedback)

The loop is bounded by MAX_REVISIONS so a picky critic cannot spin forever.
The agents and chains are reused unchanged from `agents.py`; only the
orchestration changes.
"""

import re
from typing import Optional, TypedDict

from langgraph.graph import END, START, StateGraph

from agents import build_reader_agent, build_search_agent, critic_chain, writer_chain

PASS_SCORE = 7.0      # critic rating (out of 10) at which a report is accepted
MAX_REVISIONS = 2     # extra writer passes after the first draft


class ResearchState(TypedDict):
    topic: str
    search_results: str
    scraped_content: str
    research: str            # search results + scraped content, combined
    report: str
    feedback: str            # latest critic review (full text)
    score: Optional[float]   # parsed critic rating, None if unparseable
    revisions: int           # how many revision passes the writer has done


def search_node(state: ResearchState) -> dict:
    agent = build_search_agent()
    result = agent.invoke(
        {"messages": [("user", f"Find recent, reliable and detailed information about: {state['topic']}")]}
    )
    return {"search_results": result["messages"][-1].content}


def reader_node(state: ResearchState) -> dict:
    agent = build_reader_agent()
    result = agent.invoke(
        {"messages": [("user",
            f"Based on the following search results about '{state['topic']}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]}
    )
    scraped = result["messages"][-1].content
    research = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {scraped}"
    )
    return {"scraped_content": scraped, "research": research}


def writer_node(state: ResearchState) -> dict:
    research = state["research"]
    revisions = state.get("revisions", 0)
    if state.get("feedback"):
        # Revision pass: hand the critic's feedback back to the writer.
        research = (
            f"{research}\n\n"
            f"CRITIC FEEDBACK ON THE PREVIOUS DRAFT (address every point):\n"
            f"{state['feedback']}"
        )
        revisions += 1
    report = writer_chain.invoke({"topic": state["topic"], "research": research})
    return {"report": report, "revisions": revisions}


def critic_node(state: ResearchState) -> dict:
    feedback = critic_chain.invoke({"report": state["report"]})
    match = re.search(r"Rating:\s*(\d+(?:\.\d+)?)\s*/\s*10", feedback)
    score = float(match.group(1)) if match else None
    return {"feedback": feedback, "score": score}


def route_after_critic(state: ResearchState) -> str:
    """Accept the report, or send it back to the writer with the feedback."""
    if state.get("score") is not None and state["score"] >= PASS_SCORE:
        return END
    if state.get("revisions", 0) >= MAX_REVISIONS:
        return END
    return "writer"


def build_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("search", search_node)
    graph.add_node("reader", reader_node)
    graph.add_node("writer", writer_node)
    graph.add_node("critic", critic_node)

    graph.add_edge(START, "search")
    graph.add_edge("search", "reader")
    graph.add_edge("reader", "writer")
    graph.add_edge("writer", "critic")
    graph.add_conditional_edges("critic", route_after_critic, {END: END, "writer": "writer"})
    return graph.compile()


def run_research_graph(topic: str) -> dict:
    app = build_graph()
    return app.invoke(
        {
            "topic": topic,
            "search_results": "",
            "scraped_content": "",
            "research": "",
            "report": "",
            "feedback": "",
            "score": None,
            "revisions": 0,
        }
    )


if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    final_state = run_research_graph(topic)
    print("\n Final Report\n", final_state["report"])
    print("\n Critic rating:", final_state["score"], "| revisions:", final_state["revisions"])
    print("\n Critic feedback\n", final_state["feedback"])
