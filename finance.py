from agno.agent import Agent
from agno.tools.yfinance import YFinanceTools
from agno.models.groq import Groq
from dotenv import load_dotenv
load_dotenv()
def build_agent():
    return  Agent(
        model = Groq(id="qwen/qwen3-32b"),
        tools=[YFinanceTools()],
        markdown = True,
        add_datetime_to_context=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Format your response using markdown and use tables to display data where possible."],
    )
agent = build_agent()
agent.print_response("Share the NVDA stock price and analyst recommendations", markdown=True)