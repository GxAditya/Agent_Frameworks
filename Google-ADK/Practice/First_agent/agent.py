from google.adk import Agent
from google.adk.tools import google_search 

root_agent = Agent(
    name="my_first_agent",
    model= "gemini-2.5-flash-lite", 
    description="An example agent that will answer user queries about the Sport : Cricket based on google search",
    instruction= """
    You are an expert in Cricket sport. Answer user queries about Cricket.
    """,
    tools = [google_search],)