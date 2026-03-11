from google.adk.agents import Agent, ParallelAgent, SequentialAgent
from google.adk.tools import google_search
from google.adk.apps import App

healthcare_agent = Agent(
    name="Healthcare_Agent",
    model = "gemini-3-pro-preview",
    tools= [google_search],
    instruction= "you are intelligent healthcare agent, need to search in google_search for information",
    output_key= "healthcare_agent_output"
)

research_agent = Agent(
    name= 'Research_agent',
    model = "gemini-3-pro-preview",
    tools= [google_search],
    instruction= """
    You are advanced research_agent. you have good ability to search in google. research about
    given topic wisey and give the highlevel information
    """,
    output_key= "research_agent_output"
    
)

# Fanout: Run both agents in parallel

research_squd= ParallelAgent(
    name= "parallel_agent",
    sub_agents=[healthcare_agent, research_agent],
)

# synthesizer agent:

synthesizer_agent= Agent(
    name= "synthesizer_agent",
    model= 'gemini-3-pro-preview',
    instruction= "synthesize the following content: /n/n {healthcare_agent_output}. /n {research_agent_output}",
    
)

# Sequential Agent:

root_agent= SequentialAgent(
    name= 'root_agent',
    sub_agents=[research_squd, synthesizer_agent],
)

# App:

app = App(
    name= "Parallel_Agent",
    root_agent= root_agent
)


