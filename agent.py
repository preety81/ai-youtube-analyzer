from agno.agent import Agent
import os
from agno.models.google import Gemini
# from agno.models.anthropic import Claude
from agno.tools.hackernews import HackerNewsTools
from dotenv import load_dotenv
load_dotenv()
# def build_agent():
#     return Agent(
#         #model=Claude(id="claude-sonnet-4-5"),
#         model=Gemini(id="gemini-2.5-flash",api_key=os.getenv("gemini_api_key") ),
#         tools=[HackerNewsTools()],
        
#         instructions="Write a report on the topic. Output only the report.",
#         markdown=True,
# )
    
# gemini_agent = build_agent()
# gemini_agent.print_response("Trending startups and products.", stream=True)

from agno.agent import Agent
from agno.models.huggingface import HuggingFace

agent = Agent(
    model=HuggingFace(
        id="meta-llama/Meta-Llama-3-8B-Instruct",
        max_tokens=4000,
        temperature=0.7,
    ),
    markdown=True
)
agent.print_response("Write a detailed horror story exactly 10 sentences long. Break the story into 5 distinct chapters: The Arrival, The Discovery, The Warning, The Confrontation, and The Eternal Silence. Ensure each sentence is unique, descriptive, and adds new information to the plot. Do not repeat phrases or words. Make it dark and atmospheric.")
