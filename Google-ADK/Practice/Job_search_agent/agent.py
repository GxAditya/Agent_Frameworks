from google.adk.agents import LlmAgent, SequentialAgent 
from google.adk import tools
import requests
from bs4 import BeautifulSoup
import json

GEMINI_MODEL = "gemini-2.5-flash-lite"



def get_linkedin_jobs_json(keywords, location, start=0):
    """
    Queries LinkedIn's guest job search API and returns data as JSON.
    """
    # The guest search API endpoint
    url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
    
    params = {
        "keywords": keywords,
        "location": location,
        "start": start  # Increments by 25 for pagination
    }
    
    # Headers to mimic a real browser and avoid blocks
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse the HTML fragment returned by the API
        soup = BeautifulSoup(response.text, 'html.parser')
        job_cards = soup.find_all('li')
        
        jobs_list = []
        for card in job_cards:
            try:
                job = {
                    "title": card.find("h3", class_="base-search-card__title").text.strip(),
                    "company": card.find("h4", class_="base-search-card__subtitle").text.strip(),
                    "location": card.find("span", class_="job-search-card__location").text.strip(),
                    "link": card.find("a", class_="base-card__full-link")['href'].split('?')[0],
                    "post_date": card.find("time")["datetime"] if card.find("time") else "N/A"
                }
                jobs_list.append(job)
            except (AttributeError, TypeError):
                continue # Skip cards with missing data
                
        return json.dumps(jobs_list, indent=4)

    except requests.exceptions.RequestException as e:
        return json.dumps({"error": str(e)})

# Example Usage:
# jobs_json = get_linkedin_jobs_json("Software Engineer", "New York")
# print(jobs_json)

# --- 1. Open Job Positions Agent ---
open_positions_agent = LlmAgent(
    name="OpenPositionsAgent",
    model=GEMINI_MODEL,
    instruction="""
You are a Job search assistant. Based on the user query do your research using the get_linkedin_jobs_json tool and,
list 5  open job positions.

For each position include:
- Job Title
- Company
- Location

Output as a numbered list.
""",
    tools=[get_linkedin_jobs_json],
    output_key="open_positions",
)

# --- 2. Interview Q&A Agent ---
interview_qa_agent = LlmAgent(
    name="InterviewQAAgent",
    model=GEMINI_MODEL,
    instruction="""
You are an interview coach. For the given query and referring to {open_positions},
create 5 common interview questions with strong sample answers.

Format:
Q: <question>
A: <answer>
""",
    output_key="interview_qa"
)

# --- 3. Interview Tips & Tricks Agent ---
interview_tips_agent = LlmAgent(
    name="InterviewTipsAgent",
    model=GEMINI_MODEL,
    instruction="""
You are a career mentor. Provide practical tips & tricks to excel in interviews in 200 words
for the user query. Use {open_positions} to tailor your advice. ALso advise on {interview_qa}.

Cover:
- How to research the company
- What to prepare technically
- Behavioral interview strategies
- Body language & communication tips

Output as a bulleted list.
""",
    output_key="interview_tips"
)

# --- Combine into Sequential LLM Pipeline ---
interview_prep_pipeline = SequentialAgent(
    name="InterviewPrepPipeline",
    sub_agents=[open_positions_agent, interview_qa_agent, interview_tips_agent],
    description="Suggests open jobs, interview Q&A, and preparation tips"
)

# Root agent
root_agent = interview_prep_pipeline

















