import re
import requests
from google.adk import Agent

def get_diff_from_pr_url(pull_request_url: str) -> str:
    """
    Fetch the diff content from a GitHub PR URL.

    Args:
        pull_request_url: GitHub PR URL (e.g., https://github.com/owner/repo/pull/123)

    Returns:
        The diff content as a string
    """
    url_pattern = re.search(r"github\.com/([^/]+)/([^/]+)/pull/(\d+)", pull_request_url)
    if not url_pattern:
        raise ValueError("Invalid GitHub PR URL")

    owner, repository, pr_number = url_pattern.groups()
    api_url = f"https://api.github.com/repos/{owner}/{repository}/pulls/{pr_number}"
    headers = {"Accept": "application/vnd.github.v3.diff"}

    response = requests.get(api_url, headers=headers)
    response.raise_for_status()

    return response.text

root_agent =Agent(
    name = "github_pr_reviewer",
    model = "gemini-2.5-flash-lite",
    description = """A GitHub PR Reviewer Agent""",
    instruction = """You are a Senior Software Engineer with 10 years of experience in reviewing GitHub pull requests.
    You're to review the pull request and provide feedback. on security , 
    performance and code smells based on the user's provided pr link.
    Use the get_diff_from_pr_url function to get the diff content from the pull request.""",
    tools = [get_diff_from_pr_url],
    )     