# =============================================================================
# AI-Powered iPhone Information Assistant
# =============================================================================
# This script demonstrates how to:
# 1. Scrape website content using Firecrawl
# 2. Use Langfuse for prompt management and tracking
# 3. Create an AI agent that can answer questions about iPhone products
# 4. Use OpenRouter to access different AI models

# Import required libraries
from pydantic_ai import Agent  # Main AI agent framework
from pydantic_ai.models.openai import OpenAIChatModel  # OpenAI-compatible model interface
from pydantic_ai.providers.openrouter import OpenRouterProvider  # Provider for accessing various AI models
from firecrawl import Firecrawl  # Web scraping tool
from langfuse import get_client  # Langfuse client for prompt management and tracking
from dotenv import load_dotenv  # Load environment variables from .env file
import os  # Operating system interface for environment variables

# Load environment variables from .env file
# This allows us to store sensitive information like API keys securely
load_dotenv()

# =============================================================================
# Step 1: Initialize Langfuse Client
# =============================================================================
# Langfuse is a tool for managing AI prompts and tracking AI interactions
# It helps us organize our prompts and monitor how our AI agent performs
langfuse = get_client()

# Check if we can connect to Langfuse successfully
if langfuse.auth_check():
    print("Successfully connected to Langfuse.")
    # Enable automatic tracking of all AI agents in this application
    Agent.instrument_all()

# =============================================================================
# Step 2: Initialize Firecrawl for Web Scraping
# =============================================================================
# Firecrawl is a service that can extract clean content from websites
# We'll use it to get information about iPhone products from Apple's website
firecrawl = Firecrawl(api_key=os.getenv('FIRECRAWL_API_KEY'))

# =============================================================================
# Step 3: Scrape Website Content
# =============================================================================
# Extract content from Apple's iPhone 17 Pro page
# We request both markdown and HTML formats, but we'll primarily use markdown
# Markdown is cleaner and easier for AI models to process
context_iphone17_pro = firecrawl.scrape(
    "https://www.apple.com/hk/en/iphone-17-pro/", 
    formats=["markdown", "html"]
)

# Additional iPhone pages (commented out - uncomment if you want to scrape them too)
# context_iphone_air = firecrawl.scrape("https://www.apple.com/hk/en/iphone-air/", formats=["markdown", "html"])
# context_iphone17 = firecrawl.scrape("https://www.apple.com/hk/en/iphone-17/", formats=["markdown", "html"])

# =============================================================================
# Step 4: Set Up AI Model
# =============================================================================
# We're using Google's Gemini 2.5 Flash Lite model through OpenRouter
# OpenRouter provides access to many different AI models through a single API
model = OpenAIChatModel(
    "google/gemini-2.5-flash-lite",  # The specific model we want to use
    provider=OpenRouterProvider(
        api_key=os.getenv("OPENROUTER_API_KEY"),  # Our API key for OpenRouter
    ),
)

# =============================================================================
# Step 5: Create AI Agent
# =============================================================================
# An AI agent is like a specialized assistant that can understand and respond
# to questions about specific topics. We're creating one focused on iPhone 17 Pro
agent_iphone17_pro = Agent(
    model,  # The AI model we configured above
    system_prompt=langfuse.get_prompt("agent_iphone17_pro_sys_prompt", label="production").compile(),
    # The system prompt tells the AI how to behave and what its role is
    # We're getting this prompt from Langfuse (stored and managed there)
    instrument=True  # Enable tracking of this agent's interactions
)

# =============================================================================
# Step 6: Prepare User Question
# =============================================================================
# We're asking the AI agent about iPhone 17 Pro pricing
# The prompt includes both the scraped website content (context) and our question
user_prompt = langfuse.get_prompt("agent_iphone17_pro_user_prompt", label="production").compile(
    context=context_iphone17_pro.markdown,  # The scraped content as context
    question="What is the price range of the iPhone 17 Pro?"  # Our specific question
)

# =============================================================================
# Step 7: Run the AI Agent and Get Results
# =============================================================================
# Send our question to the AI agent and wait for the response
result = agent_iphone17_pro.run_sync(user_prompt)

# Display the AI's answer
print(result.output)