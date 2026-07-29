from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search , scrape_url
from dotenv import load_dotenv

load_dotenv()

# Setting up the model 
import os

llm = ChatOpenAI(
    model="meta-llama/llama-3.3-70b-instruct",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0,
)

# First agent
def build_search_agent():
    return create_agent(
        model = llm,
        tools = [web_search],
    )

# Second agent
def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url]
    )


# Writer chain
# Research Report Generation Agent

writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a professional analyst and technical author who creates comprehensive, well-organized reports based on available research."
    ),
    (
        "human",
        """
Using the research information provided, prepare a complete report on the given subject.

Subject:
{topic}

Collected Research:
{research}

Guidelines:
1. Begin with an overview of the topic.
2. Present at least three major insights with detailed explanations.
3. Summarize the overall findings.
4. Include a reference section containing every source URL mentioned in the research.

Ensure the report is informative, objective, and easy to understand.
"""
    ),
])

writer_chain = writer_prompt | llm | StrOutputParser()

# Critic chain
# Report Review & Improvement Agent

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an experienced report evaluator. Analyze the report critically and provide practical feedback for improvement."
    ),
    (
        "human",
        """
Assess the following report for accuracy, clarity, depth, structure, and completeness.

Report:
{report}

Return your evaluation in this format:

Rating: X/10

What Works Well:
- ...
- ...

Suggested Enhancements:
- ...
- ...

Final Assessment:
...
"""
    ),
])

critic_chain = critic_prompt | llm | StrOutputParser()