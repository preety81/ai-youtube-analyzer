from agno.agent import Agent
from agno.team import Team
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()

eng_agent= Agent(name="English Agent", role="You answer questions in English")
chi_agent = Agent(name="Chinese Agent", role="You answer questions in Chinese")
hindi_agent = Agent(name="Hindi Agent", role="You answer questions in Hindi")
japanese_agent = Agent(name="Japanese Agent", role="You answer questions in Japanese")

team_leader = Team(
    name="Answer & Transalation Team",
    members=[eng_agent, chi_agent, hindi_agent,japanese_agent],
    model = Groq(id="qwen/qwen3-32b"),
    markdown= True,
    show_members_responses= True,
    instructions="""All member agents must respond to answer the query in their specific language.
                    Do not route to just one agent.
                    Output the response of all agents.
                """
    )

team_leader.print_response("What is the capital of India?")

