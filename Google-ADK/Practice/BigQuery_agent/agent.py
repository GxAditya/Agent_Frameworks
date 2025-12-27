from google.adk import Agent
import google.auth
from google.adk.tools.bigquery import BigQueryCredentialsConfig , BigQueryToolset
from google.adk.tools.bigquery.config import BigQueryToolConfig , WriteMode

tool_config = BigQueryToolConfig(write_mode=WriteMode.BLOCKED)

# This application uses default google cloud credentials exported in the terminal , 
#for external env credentials see external_env_example.py file for implementation

application_default_credentials , _ = google.auth.default()

credentials_config = BigQueryCredentialsConfig(credentials=application_default_credentials)

# Instantiate a BigQuery toolset
bigquery_toolset = BigQueryToolset(
    credentials_config=credentials_config, bigquery_tool_config=tool_config
)

root_agent = Agent(
    name="BigQuery_Agent",
    model="gemini-2.5-flash",
    description=(
        "Agent to answer questions about BigQuery data and models and execute"
        " SQL queries."
    ),
    instruction="""\
        You are a data science agent with access to several BigQuery tools.
        Make use of those tools to answer the user's questions.
    """,
    tools=[bigquery_toolset],
)