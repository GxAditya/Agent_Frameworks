from google.adk.agents  import ParallelAgent, LlmAgent

GEMINI_MODEL = "gemini-2.5-flash-lite"

# Blog Content Agent
blog_agent = LlmAgent(
    name="BlogAgent",
    model=GEMINI_MODEL,
    instruction="""
You are a technical blogging expert. Suggest an engaging blog outline and content ideas 
on the topic based on user input github repository link.
Output as:
- Suggested Title
- Blog Outline (3-5 headings)
- Key Points under each heading
""",
    output_key="blog_content"
)

# YouTube Script Agent
youtube_agent = LlmAgent(
    name="YouTubeAgent",
    model=GEMINI_MODEL,
    instruction="""
You are a YouTube content strategist. Create:
1. A catchy title
2. A video script (short, conversational, < 2 min read)
3. A YouTube description (SEO-friendly, with 3-4 keywords)
for the topic based on user input github repository link.
""",
    output_key="youtube_content"
)

# Instagram Reels Agent
twitter_agent = LlmAgent(
    name="TwitterAgent",
    model=GEMINI_MODEL,
    instruction="""
You are a social media content creator. Suggest 3 Twitter/X post ideas for the topic based on user input github repository link.
For each post, provide:
- Hook line
- Quick script idea
- Suggested hashtags
""",
    output_key="twitter_content"
)

# Parallel Content Creator Agent
product_content_agent = ParallelAgent(
    name="ProductContentAgent",
    sub_agents=[blog_agent, youtube_agent, twitter_agent],
    description="Generates blog ideas, YouTube video content, and Twitter/X post ideas in parallel."
)

# Root agent (for ADK compatibility)
root_agent = product_content_agent