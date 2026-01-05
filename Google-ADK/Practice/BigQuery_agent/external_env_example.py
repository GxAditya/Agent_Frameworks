import os
import dotenv
from google.adk.agents import Agent
from google.adk.tools.bigquery import BigQueryCredentialsConfig, BigQueryToolset
import google.auth

# Load variables from .env into os.environ
dotenv.load_dotenv()

# ADK will now find GOOGLE_APPLICATION_CREDENTIALS in the environment
credentials, project = google.auth.default()

# Configure BigQuery with these credentials
credentials_config = BigQueryCredentialsConfig(credentials=credentials)
bigquery_toolset = BigQueryToolset(credentials_config=credentials_config)

# Initialize your agent
#agent = Agent(
#    name="bigquery_agent",
#    tools=[bigquery_toolset],
#    # ... other configurations
#)
#